import contextlib
import importlib.util
import io
import re
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "build_compliance_site", REPO_ROOT / "scripts/build-compliance-site.py"
)
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

PAGE = """<!doctype html>
<html><head>
  <link rel="canonical" href="/compliance/termos.html">
  <meta property="og:image" content="{og}">
  <meta property="og:url" content="https://hub.grupocsv.com/termos">
  <link rel="icon" href="/favicons/favicon.ico">
  <style>.x{{background:url('/compliance/axiacare/bg.png')}}</style>
</head><body>
  <img src="/assets/visual-identity/grupo-csv/logo.png" alt="">
  <a href="/compliance/">Central</a>
  <a href="https://hub.grupocsv.com/compliance/axiacare/termos">Termos</a>
  <a href="https://hub.grupocsv.com/compliance">Central</a>
  <a href="/compliance/axiacare/termos#escopo">Escopo</a>
  <a href="https://grupocsv.com">Site</a>
  <a href="https://assets.grupocsv.com/documentos/x.pdf">PDF</a>
  <a href="mailto:compliance@grupocsv.com">E-mail</a>
</body></html>
"""


def make_repo(root: Path, og="https://hub.grupocsv.com/og/og_compliance.png", with_logo=True):
    (root / "compliance/axiacare").mkdir(parents=True)
    (root / "compliance/termos.html").write_text(PAGE.format(og=og), encoding="utf-8")
    (root / "compliance/index.html").write_text("<html><body><a href='/compliance/termos'>t</a></body></html>", encoding="utf-8")
    (root / "compliance/axiacare/termos.html").write_text("<html><body>ok</body></html>", encoding="utf-8")
    (root / "compliance/axiacare/bg.png").write_bytes(b"png")
    if with_logo:
        (root / "assets/visual-identity/grupo-csv").mkdir(parents=True)
        (root / "assets/visual-identity/grupo-csv/logo.png").write_bytes(b"logo")
    (root / "docs/public/favicons").mkdir(parents=True)
    (root / "docs/public/favicons/favicon.ico").write_bytes(b"ico")
    (root / "docs/public/og").mkdir(parents=True)
    (root / "docs/public/og/og_compliance.png").write_bytes(b"og")


def run_main(argv):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = mod.main(argv)
    return code, out.getvalue(), err.getvalue()


class RewriteUrlTest(unittest.TestCase):
    def test_internal_links_become_root_relative(self):
        self.assertEqual(mod.rewrite_url("/compliance/"), "/")
        self.assertEqual(mod.rewrite_url("/compliance"), "/")
        self.assertEqual(mod.rewrite_url("/compliance/axiacare/termos"), "/axiacare/termos")
        self.assertEqual(mod.rewrite_url("/compliance/termos.html#escopo"), "/termos.html#escopo")
        self.assertEqual(mod.rewrite_url("https://hub.grupocsv.com/compliance/thera/termos"), "/thera/termos")
        self.assertEqual(mod.rewrite_url("https://hub.grupocsv.com/compliance"), "/")

    def test_hub_assets_and_og(self):
        self.assertEqual(
            mod.rewrite_url("https://hub.grupocsv.com/og/og_compliance.png"),
            "https://compliance.grupocsv.com/og/og_compliance.png",
        )
        self.assertEqual(mod.rewrite_url("https://hub.grupocsv.com/favicons/favicon.ico"), "/favicons/favicon.ico")

    def test_other_sites_untouched(self):
        for url in (
            "https://grupocsv.com",
            "https://assets.grupocsv.com/documentos/compliance/NDA_AxiaCare.pdf",
            "mailto:compliance@grupocsv.com",
            "#topo",
            "/compliancex/a",
            "data:image/svg+xml;base64,AAA",
        ):
            self.assertEqual(mod.rewrite_url(url), url)

    def test_page_url(self):
        P = mod.PurePosixPath
        self.assertEqual(mod.page_url(P("index.html")), "https://compliance.grupocsv.com/")
        self.assertEqual(mod.page_url(P("axiacare/termos.html")), "https://compliance.grupocsv.com/axiacare/termos")


class BuildFixtureTest(unittest.TestCase):
    def test_build_rewrites_and_copies(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            make_repo(repo)
            out = Path(tmp) / "out"
            report = mod.build(repo, out)
            html = (out / "termos.html").read_text(encoding="utf-8")
            self.assertIn('href="/"', html)
            self.assertIn('href="/axiacare/termos"', html)
            self.assertIn('href="/axiacare/termos#escopo"', html)
            self.assertIn("url('/axiacare/bg.png')", html)
            self.assertIn('content="https://compliance.grupocsv.com/og/og_compliance.png"', html)
            self.assertIn('<meta property="og:url" content="https://compliance.grupocsv.com/termos">', html)
            self.assertIn('<link rel="canonical" href="https://compliance.grupocsv.com/termos">', html)
            self.assertIn('href="https://grupocsv.com"', html)
            self.assertIn('href="https://assets.grupocsv.com/documentos/x.pdf"', html)
            self.assertIn('href="mailto:compliance@grupocsv.com"', html)
            self.assertNotIn("/compliance/", html)
            self.assertTrue((out / "assets/visual-identity/grupo-csv/logo.png").is_file())
            self.assertTrue((out / "favicons/favicon.ico").is_file())
            self.assertTrue((out / "og/og_compliance.png").is_file())
            self.assertEqual(report["missing_sources"], [])
            self.assertEqual(mod.check_site(out)[0], [])

    def test_missing_og_image_falls_back(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            make_repo(repo, og="/logo_axia.png")
            out = Path(tmp) / "out"
            report = mod.build(repo, out)
            html = (out / "termos.html").read_text(encoding="utf-8")
            self.assertIn('<meta property="og:image" content="https://compliance.grupocsv.com/og/og_compliance.png">', html)
            self.assertEqual(report["og_fallbacks"], {"termos.html": ["/logo_axia.png"]})

    def test_check_fails_when_referenced_file_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            make_repo(repo, with_logo=False)
            code, _, err = run_main(["--check", "--repo", str(repo)])
            self.assertEqual(code, 1)
            self.assertIn("/assets/visual-identity/grupo-csv/logo.png", err)

    def test_check_site_reports_deleted_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            make_repo(repo)
            out = Path(tmp) / "out"
            mod.build(repo, out)
            (out / "axiacare/termos.html").unlink()
            errors, _ = mod.check_site(out)
            self.assertTrue(any("/axiacare/termos" in e for e in errors), errors)

    def test_check_site_reports_remaining_hub_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "site"
            out.mkdir()
            (out / "index.html").write_text(
                '<html><head><meta property="og:image" content="https://hub.grupocsv.com/og/x.png"></head>'
                '<body><a href="/compliance/termos">t</a>'
                '<script>var u="https://hub.grupocsv.com/assets/x.png"</script></body></html>',
                encoding="utf-8",
            )
            errors, _ = mod.check_site(out)
            self.assertTrue(any("og:image" in e and "Hub" in e for e in errors), errors)
            self.assertTrue(any("/compliance" in e for e in errors), errors)
            self.assertTrue(any("hub.grupocsv.com/assets" in e for e in errors), errors)

    def test_refuses_unsafe_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "repo"
            make_repo(repo)
            with self.assertRaises(SystemExit):
                mod.build(repo, repo)
            with self.assertRaises(SystemExit):
                mod.build(repo, repo / "compliance")


class RealSiteTest(unittest.TestCase):
    """Gera o site a partir do compliance/ real do repositório."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.tmp.name) / "site"
        cls.report = mod.build(REPO_ROOT, cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def test_check_passes(self):
        errors, _ = mod.check_site(self.out)
        self.assertEqual(errors, [])
        self.assertEqual(self.report["missing_sources"], [])

    def test_all_compliance_files_at_root(self):
        src = sorted(p.relative_to(REPO_ROOT / "compliance").as_posix()
                     for p in (REPO_ROOT / "compliance").rglob("*") if p.is_file())
        self.assertEqual(len(src), len(self.report["compliance_files"]))
        for rel in src:
            self.assertTrue((self.out / rel).is_file(), rel)

    def test_hub_files_copied(self):
        copied = {p for p, _ in self.report["hub_files"]}
        logos = {p for p in copied if p.startswith("/assets/visual-identity/")}
        self.assertEqual(len(logos), 4, logos)
        for brand in ("grupo-csv", "thera", "axiacare", "medvalor"):
            self.assertTrue(any(f"/assets/visual-identity/{brand}/" in p for p in logos), brand)
        self.assertIn("/og/og_compliance.png", copied)
        self.assertIn("/favicons/favicon.ico", copied)

    def test_no_dead_og_images(self):
        for page in self.out.rglob("*.html"):
            html = page.read_text(encoding="utf-8")
            for m in re.finditer(r'<meta (?:property|name)="(?:og|twitter):image" content="([^"]+)"', html):
                self.assertEqual(m.group(1), "https://compliance.grupocsv.com/og/og_compliance.png", page)

    def test_topo_button_never_covers_footer(self):
        # Mesma solução em todas as páginas: rodapé com folga inferior maior
        # que a área ocupada pelo botão fixo e botão oculto com o rodapé visível.
        for page in sorted((REPO_ROOT / "compliance").rglob("*.html")):
            html = page.read_text(encoding="utf-8")
            if 'id="btnTop"' not in html:
                continue
            self.assertIn("footer{margin-bottom:96px}", html, page)
            self.assertIn("footVisible", html, page)


class RedirectsFileTest(unittest.TestCase):
    def test_rules_format(self):
        lines = [
            ln.strip() for ln in (REPO_ROOT / "cloudflare/compliance-redirects").read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.strip().startswith("#")
        ]
        rules = {}
        for ln in lines:
            src, dst, code = ln.split()
            self.assertEqual(code, "301")
            self.assertTrue(dst.startswith("https://compliance.grupocsv.com/"), dst)
            rules[src] = dst
        self.assertEqual(rules["/compliance"], "https://compliance.grupocsv.com/")
        self.assertEqual(rules["/compliance/*"], "https://compliance.grupocsv.com/:splat")


if __name__ == "__main__":
    unittest.main()


class TextReplacementsTest(unittest.TestCase):
    def test_no_hub_mentions_left_in_real_site(self):
        import tempfile
        repo = Path(__file__).resolve().parents[2]
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "site"
            report = mod.build(repo, out)
            for page in report["pages"]:
                text = (out / page).read_text(encoding="utf-8")
                self.assertNotIn("hub.grupocsv.com", text, page)
            index = (out / "index.html").read_text(encoding="utf-8")
            self.assertIn('href="https://grupocsv.com"', index)
