#!/usr/bin/env python3
"""
build-compliance-site.py
Site estático próprio da Central de Compliance (compliance.grupocsv.com).

Como usar
---------
  python3 scripts/build-compliance-site.py            # gera _site-compliance/
  python3 scripts/build-compliance-site.py --out DIR  # gera em outro diretório
  python3 scripts/build-compliance-site.py --check    # gera num diretório
                                                      # temporário e valida

O que o build faz
-----------------
1. Copia compliance/ para a raiz do site (compliance/index.html -> /index.html,
   compliance/axiacare/termos.html -> /axiacare/termos.html).
2. Reescreve os links internos /compliance/... e
   https://hub.grupocsv.com/compliance/... para caminhos a partir da raiz.
   Links absolutos para outros sites (grupocsv.com, assets.grupocsv.com,
   mailto:) ficam como estão.
3. Copia o que as páginas carregam do Hub: os logotipos referenciados em
   /assets/visual-identity/, os favicons (docs/public/favicons -> /favicons/)
   e a imagem de compartilhamento (docs/public/og/og_compliance.png ->
   /og/og_compliance.png).
4. og:image e twitter:image passam a apontar para
   https://compliance.grupocsv.com/og/...; uma imagem que não existe no site
   (por exemplo /logo_axia.png) cai na og_compliance.png. og:url e
   <link rel="canonical"> passam a ser o endereço da própria página em
   https://compliance.grupocsv.com/.

O --check falha (código 1) se alguma referência local (src, href,
og:image/twitter:image, url() de CSS) não existir no site gerado, ou se
restar referência a hub.grupocsv.com/assets, /favicons, /og ou /compliance/.

O que falta para entrar no ar (feito à parte, fora deste script)
----------------------------------------------------------------
- Um Worker com arquivos estáticos da Cloudflare (ou site equivalente) com o
  diretório gerado como "assets.directory" e html_handling
  "auto-trailing-slash", ligado ao domínio personalizado
  compliance.grupocsv.com.
- Publicar esse diretório num deploy próprio (o deploy.yml do Hub não é
  alterado por este script).
- Só depois disso, aplicar no Hub as regras de cloudflare/compliance-redirects
  (/compliance e /compliance/* -> https://compliance.grupocsv.com/, 301).

Sem dependências externas (somente a biblioteca padrão do Python 3).
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT = "_site-compliance"

SITE_ORIGIN = "https://compliance.grupocsv.com"
HUB_HOST = "hub.grupocsv.com"

# Menções em texto corrido (cláusulas e modelos de e-mail) que viram o endereço novo.
TEXT_REPLACEMENTS = (
    ("https://hub.grupocsv.com/autorizacao-parceria", "https://compliance.grupocsv.com/autorizacao-parceria"),
    ("hub.grupocsv.com/privacidade", "compliance.grupocsv.com/privacidade"),
    ("hub.grupocsv.com/compliance", "compliance.grupocsv.com"),
)
SITE_HOST = "compliance.grupocsv.com"

FAVICONS_SRC = Path("docs/public/favicons")
OG_SRC = Path("docs/public/og/og_compliance.png")
OG_PATH = "/og/og_compliance.png"
OG_FALLBACK_URL = SITE_ORIGIN + OG_PATH

TEXT_SUFFIXES = {".html", ".htm", ".css"}
IMAGE_META_KEYS = {"og:image", "og:image:url", "og:image:secure_url", "twitter:image", "twitter:image:src"}
URL_META_KEYS = {"og:url"}

ATTR_RE = re.compile(r"""(?P<pre>\s(?P<name>href|src|content|action|poster)\s*=\s*)(?P<q>["'])(?P<val>.*?)(?P=q)""", re.I | re.S)
TAG_RE = re.compile(r"<(?P<tag>meta|link)\b[^>]*>", re.I | re.S)
CSS_URL_RE = re.compile(r"""url\(\s*(?P<q>["']?)(?P<val>[^"')]+)(?P=q)\s*\)""", re.I)
FORBIDDEN_TEXT_RE = re.compile(r"hub\.grupocsv\.com/(?:(?:assets|favicons|og)(?=[/\"'\s)?#]|$)|compliance/)", re.I)
HUB_MENTION_RE = re.compile(r"hub\.grupocsv\.com[^\s\"'<>)]*", re.I)
SKIP_SCHEMES = ("mailto:", "tel:", "data:", "javascript:", "about:", "blob:")


# --------------------------------------------------------------------------
# Reescrita de endereços
# --------------------------------------------------------------------------

def _strip_compliance_prefix(path: str) -> str:
    """'/compliance/x' -> '/x'; '/compliance' e '/compliance/' -> '/'."""
    if path == "/compliance" or path == "/compliance/":
        return "/"
    if path.startswith("/compliance/"):
        return path[len("/compliance"):]
    return path


def rewrite_url(value: str) -> str:
    """Reescreve um endereço do Hub para o site de compliance."""
    raw = value.strip()
    if not raw or raw.startswith("#") or raw.lower().startswith(SKIP_SCHEMES):
        return value
    parts = urlsplit(raw)
    if parts.scheme in ("http", "https") or raw.startswith("//"):
        if (parts.hostname or "").lower() != HUB_HOST:
            return value
        path = parts.path or "/"
        tail = (("?" + parts.query) if parts.query else "") + (("#" + parts.fragment) if parts.fragment else "")
        if path == "/compliance" or path.startswith("/compliance/"):
            return _strip_compliance_prefix(path) + tail
        if path.startswith("/og/"):
            return SITE_ORIGIN + path + tail
        if path.startswith("/assets/") or path.startswith("/favicons/"):
            return path + tail
        return value
    if raw.startswith("/"):
        path, sep, tail = raw.partition("?") if "?" in raw else raw.partition("#")
        new_path = _strip_compliance_prefix(path)
        if new_path != path:
            return new_path + sep + tail
    return value


def page_url(rel: PurePosixPath) -> str:
    """Endereço público de uma página do site (sem .html, como o Worker serve)."""
    parts = list(rel.parts)
    if parts[-1] == "index.html":
        return SITE_ORIGIN + "/" + "".join(p + "/" for p in parts[:-1])
    parts[-1] = parts[-1][: -len(".html")] if parts[-1].endswith(".html") else parts[-1]
    return SITE_ORIGIN + "/" + "/".join(parts)


def _attr(tag: str, name: str) -> str | None:
    m = re.search(r"""\s%s\s*=\s*(["'])(.*?)\1""" % re.escape(name), tag, re.I | re.S)
    return m.group(2) if m else None


def _set_attr(tag: str, name: str, value: str) -> str:
    pattern = re.compile(r"""(\s%s\s*=\s*)(["'])(.*?)\2""" % re.escape(name), re.I | re.S)
    return pattern.sub(lambda m: m.group(1) + m.group(2) + value + m.group(2), tag, count=1)


class Rewriter:
    def __init__(self, out_dir: Path, rel: PurePosixPath):
        self.out_dir = out_dir
        self.rel = rel
        self.og_fallbacks: list[str] = []

    def _local_exists(self, url: str) -> bool:
        path = local_path_for(url, self.rel)
        return path is not None and resolve_in_site(self.out_dir, path) is not None

    def _image_meta(self, value: str) -> str:
        new = rewrite_url(value)
        parts = urlsplit(new)
        if parts.scheme in ("http", "https") and (parts.hostname or "").lower() not in (SITE_HOST,):
            return new  # imagem hospedada em outro site: fica como está
        if not self._local_exists(new):
            self.og_fallbacks.append(value)
            return OG_FALLBACK_URL
        if new.startswith("/"):
            return SITE_ORIGIN + new
        return new

    def _tag(self, m: re.Match) -> str:
        tag = m.group(0)
        if m.group("tag").lower() == "meta":
            key = (_attr(tag, "property") or _attr(tag, "name") or "").strip().lower()
            content = _attr(tag, "content")
            if content is None:
                return tag
            if key in IMAGE_META_KEYS:
                return _set_attr(tag, "content", self._image_meta(content))
            if key in URL_META_KEYS:
                return _set_attr(tag, "content", page_url(self.rel))
            return tag
        rel_attr = (_attr(tag, "rel") or "").strip().lower().split()
        if "canonical" in rel_attr and _attr(tag, "href") is not None:
            return _set_attr(tag, "href", page_url(self.rel))
        return tag

    def rewrite_html(self, text: str) -> str:
        text = TAG_RE.sub(self._tag, text)
        text = ATTR_RE.sub(lambda m: m.group("pre") + m.group("q") + rewrite_url(m.group("val")) + m.group("q"), text)
        text = CSS_URL_RE.sub(lambda m: "url(" + m.group("q") + rewrite_url(m.group("val")) + m.group("q") + ")", text)
        return text


# --------------------------------------------------------------------------
# Resolução de caminhos no site gerado
# --------------------------------------------------------------------------

def local_path_for(url: str, page_rel: PurePosixPath) -> str | None:
    """Caminho dentro do site ('/x/y') para um endereço local; None se externo."""
    raw = url.strip()
    if not raw or raw.startswith("#") or raw.lower().startswith(SKIP_SCHEMES):
        return None
    parts = urlsplit(raw)
    if parts.scheme or raw.startswith("//"):
        if parts.scheme in ("http", "https", "") and (parts.hostname or "").lower() == SITE_HOST:
            return unquote(parts.path or "/")
        return None
    path = unquote(parts.path)
    if not path:
        return None  # só query/fragmento: aponta para a própria página
    if not path.startswith("/"):
        base = PurePosixPath("/") / page_rel.parent
        joined = str(base / path)
        if path.endswith("/"):
            joined += "/"
        path = joined
    return path


def resolve_in_site(out_dir: Path, path: str) -> Path | None:
    """Arquivo que o servidor estático entregaria para 'path' (ou None)."""
    segs = []
    for seg in path.split("/"):
        if seg in ("", "."):
            continue
        if seg == "..":
            if not segs:
                return None
            segs.pop()
            continue
        segs.append(seg)
    target = out_dir.joinpath(*segs) if segs else out_dir
    candidates = []
    if path.endswith("/") or not segs:
        candidates.append(target / "index.html")
    else:
        candidates.append(target)
        if not PurePosixPath(segs[-1]).suffix:
            candidates.append(target.with_name(segs[-1] + ".html"))
            candidates.append(target / "index.html")
    for c in candidates:
        if c.is_file():
            return c
    return None


# --------------------------------------------------------------------------
# Build
# --------------------------------------------------------------------------

def _safe_reset(out_dir: Path, repo_root: Path) -> None:
    out_res = out_dir.resolve()
    repo_res = repo_root.resolve()
    forbidden = {repo_res, repo_res / "compliance", Path("/").resolve(), Path.home().resolve()}
    if out_res in forbidden or out_res in repo_res.parents or (out_res / ".git").exists():
        raise SystemExit(f"recusado: diretório de saída inseguro: {out_res}")
    if out_res.exists():
        shutil.rmtree(out_res)
    out_res.mkdir(parents=True)


def _copy(src: Path, dst: Path, copied: list[tuple[str, int]], out_dir: Path) -> None:
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst)
    copied.append(("/" + dst.relative_to(out_dir).as_posix(), dst.stat().st_size))


def _referenced_hub_assets(text: str) -> set[str]:
    refs = set()
    for m in ATTR_RE.finditer(text):
        refs.add(m.group("val"))
    for m in CSS_URL_RE.finditer(text):
        refs.add(m.group("val"))
    found = set()
    for ref in refs:
        new = rewrite_url(ref)
        path = urlsplit(new).path if not urlsplit(new).scheme else None
        if path and path.startswith("/assets/"):
            found.add(unquote(path))
    return found


def build(repo_root: Path, out_dir: Path) -> dict:
    """Gera o site em out_dir. Devolve um relatório do que foi feito."""
    src_dir = repo_root / "compliance"
    if not src_dir.is_dir():
        raise SystemExit(f"não encontrado: {src_dir}")
    _safe_reset(out_dir, repo_root)
    out_dir = out_dir.resolve()

    pages: list[PurePosixPath] = []
    compliance_files: list[tuple[str, int]] = []
    for src in sorted(src_dir.rglob("*")):
        rel = src.relative_to(src_dir)
        if src.is_dir() or any(p.startswith(".") for p in rel.parts):
            continue
        _copy(src, out_dir / rel, compliance_files, out_dir)
        if src.suffix.lower() in (".html", ".htm"):
            pages.append(PurePosixPath(rel.as_posix()))

    # Arquivos que as páginas carregam do Hub.
    hub_files: list[tuple[str, int]] = []
    missing_sources: list[str] = []
    asset_paths: set[str] = set()
    for rel in pages:
        asset_paths |= _referenced_hub_assets((out_dir / rel).read_text(encoding="utf-8"))
    for path in sorted(asset_paths):
        src = repo_root / path.lstrip("/")
        if src.is_file():
            _copy(src, out_dir / path.lstrip("/"), hub_files, out_dir)
        else:
            missing_sources.append(path)
    fav_dir = repo_root / FAVICONS_SRC
    if fav_dir.is_dir():
        for src in sorted(fav_dir.iterdir()):
            if src.is_file() and not src.name.startswith("."):
                _copy(src, out_dir / "favicons" / src.name, hub_files, out_dir)
    else:
        missing_sources.append(str(FAVICONS_SRC))
    og_src = repo_root / OG_SRC
    if og_src.is_file():
        _copy(og_src, out_dir / OG_PATH.lstrip("/"), hub_files, out_dir)
    else:
        missing_sources.append(str(OG_SRC))

    # Reescrita, depois que tudo está copiado (o fallback de og:image depende disso).
    og_fallbacks: dict[str, list[str]] = {}
    for rel in pages:
        target = out_dir / rel
        rw = Rewriter(out_dir, rel)
        text = target.read_text(encoding="utf-8")
        new = rw.rewrite_html(text)
        if new != text:
            target.write_text(new, encoding="utf-8")
        if rw.og_fallbacks:
            og_fallbacks[rel.as_posix()] = rw.og_fallbacks
    # Textos que citam endereços do Hub e passam a valer no endereço novo.
    text_fixes: list[str] = []
    for rel in pages:
        target = out_dir / rel
        text = target.read_text(encoding="utf-8")
        new = text
        for old, repl in TEXT_REPLACEMENTS:
            new = new.replace(old, repl)
        if rel.as_posix() == "index.html":
            new = new.replace(
                '<a href="/" target="_self" class="hub-back-btn" title="Voltar ao Hub CSV">',
                '<a href="https://grupocsv.com" target="_self" class="hub-back-btn" title="Ir para o site do Grupo CSV">',
            )
            new = re.sub(r'(class="hub-back-btn" title="Ir para o site do Grupo CSV">(?:<svg.*?</svg>)?)Hub CSV</a>',
                         r'\1Grupo CSV</a>', new, count=1, flags=re.S)
        if new != text:
            target.write_text(new, encoding="utf-8")
            text_fixes.append(rel.as_posix())
    for css in sorted(out_dir.rglob("*.css")):
        text = css.read_text(encoding="utf-8")
        new = CSS_URL_RE.sub(lambda m: "url(" + m.group("q") + rewrite_url(m.group("val")) + m.group("q") + ")", text)
        if new != text:
            css.write_text(new, encoding="utf-8")

    return {
        "out_dir": str(out_dir),
        "pages": [p.as_posix() for p in pages],
        "compliance_files": compliance_files,
        "hub_files": hub_files,
        "missing_sources": missing_sources,
        "og_fallbacks": og_fallbacks,
        "text_fixes": text_fixes,
    }


# --------------------------------------------------------------------------
# Check
# --------------------------------------------------------------------------

class RefCollector(HTMLParser):
    """Coleta referências locais de uma página: src, href, srcset, poster,
    og:image/twitter:image e url() em <style> e em atributos style."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs: list[tuple[str, str]] = []  # (origem, valor)
        self._in_style = False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        for name in ("src", "href", "poster", "action"):
            if name in a:
                self.refs.append((f"<{tag} {name}>", a[name]))
        for name in ("srcset", "imagesrcset"):
            if name in a:
                for item in a[name].split(","):
                    url = item.strip().split(" ")[0]
                    if url:
                        self.refs.append((f"<{tag} {name}>", url))
        if tag == "meta":
            key = (a.get("property") or a.get("name") or "").lower()
            if key in IMAGE_META_KEYS:
                self.refs.append((f"<meta {key}>", a.get("content", "")))
        if "style" in a:
            for m in CSS_URL_RE.finditer(a["style"]):
                self.refs.append((f"<{tag} style url()>", m.group("val")))
        if tag == "style":
            self._in_style = True

    def handle_endtag(self, tag):
        if tag == "style":
            self._in_style = False

    def handle_data(self, data):
        if self._in_style:
            for m in CSS_URL_RE.finditer(data):
                self.refs.append(("<style> url()", m.group("val")))


def check_site(out_dir: Path) -> tuple[list[str], list[str]]:
    """Valida o site gerado. Devolve (erros, avisos)."""
    out_dir = Path(out_dir).resolve()
    errors: list[str] = []
    notes: list[str] = []
    for f in sorted(out_dir.rglob("*")):
        if not f.is_file() or f.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel = PurePosixPath(f.relative_to(out_dir).as_posix())
        text = f.read_text(encoding="utf-8")
        if f.suffix.lower() == ".css":
            refs = [("url()", m.group("val")) for m in CSS_URL_RE.finditer(text)]
        else:
            parser = RefCollector()
            parser.feed(text)
            parser.close()
            refs = parser.refs
        for origin, value in refs:
            parts = urlsplit(value.strip())
            if (parts.hostname or "").lower() == HUB_HOST:
                errors.append(f"{rel}: {origin} ainda aponta para o Hub: {value}")
                continue
            path = local_path_for(value, rel)
            if path is None:
                continue
            if path == "/compliance" or path.startswith("/compliance/"):
                errors.append(f"{rel}: {origin} ainda usa o prefixo /compliance: {value}")
                continue
            if resolve_in_site(out_dir, path) is None:
                errors.append(f"{rel}: {origin} não existe no site: {value}")
        for m in FORBIDDEN_TEXT_RE.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            errors.append(f"{rel}:{line}: referência ao Hub remanescente: {m.group(0)}")
        for m in HUB_MENTION_RE.finditer(text):
            if not FORBIDDEN_TEXT_RE.match(m.group(0)):
                line = text.count("\n", 0, m.start()) + 1
                notes.append(f"{rel}:{line}: menção textual ao Hub mantida: {m.group(0)}")
    return errors, notes


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------

def _print_report(report: dict) -> None:
    print(f"site gerado em {report['out_dir']}")
    print(f"  {len(report['compliance_files'])} arquivos de compliance/ ({len(report['pages'])} páginas)")
    print(f"  {len(report['hub_files'])} arquivos trazidos do Hub:")
    for path, size in report["hub_files"]:
        print(f"    {path} ({size} bytes)")
    for page, olds in sorted(report["og_fallbacks"].items()):
        print(f"  og/twitter:image inexistente em {page} ({', '.join(olds)}) -> {OG_FALLBACK_URL}")
    for path in report["missing_sources"]:
        print(f"  AVISO: arquivo de origem não encontrado no repositório: {path}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Gera o site estático compliance.grupocsv.com a partir de compliance/.")
    ap.add_argument("--out", help=f"diretório de saída (padrão: {DEFAULT_OUT}/ na raiz do repositório)")
    ap.add_argument("--check", action="store_true", help="gera num diretório temporário e valida as referências")
    ap.add_argument("--repo", default=str(REPO_ROOT), help=argparse.SUPPRESS)
    args = ap.parse_args(argv)
    repo_root = Path(args.repo).resolve()

    if args.check:
        with tempfile.TemporaryDirectory(prefix="compliance-site-") as tmp:
            out = Path(tmp) / "site"
            report = build(repo_root, out)
            _print_report(report)
            errors, notes = check_site(out)
        for n in notes:
            print(f"  nota: {n}")
        if report["missing_sources"]:
            errors += [f"arquivo de origem ausente: {p}" for p in report["missing_sources"]]
        if errors:
            print(f"\nFALHA: {len(errors)} problema(s):", file=sys.stderr)
            for e in errors:
                print(f"  - {e}", file=sys.stderr)
            return 1
        print("\nOK: todas as referências locais existem e nenhuma aponta para o Hub.")
        return 0

    out = Path(args.out) if args.out else repo_root / DEFAULT_OUT
    report = build(repo_root, out)
    _print_report(report)
    return 0


if __name__ == "__main__":
    sys.exit(main())
