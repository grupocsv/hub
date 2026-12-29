#!/usr/bin/env python3
"""Aceitação editorial e estrutural do Signal™ S51/2026."""
import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from pypdf import PdfReader

HERE = Path(__file__).parent
SCRIPT = HERE / 'signal-pdf-gen-s51.py'
SOURCE = HERE / 's51-conteudo-aprovado.json'
APPROVED = json.loads(SOURCE.read_text(encoding='utf-8')) if SOURCE.is_file() else {}


def load_generator():
    if not SCRIPT.is_file():
        raise AssertionError('Gerador S51 ausente; não usar uma edição anterior como fallback.')
    spec = importlib.util.spec_from_file_location('signal_s51', SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SignalS51Tests(unittest.TestCase):
    def test_edicao(self):
        module = load_generator()
        self.assertEqual(module.SEMANA, '51')
        self.assertEqual(module.PERIODO, APPROVED['period'])
        self.assertEqual(module.DATA_GERACAO, '28/12/2026')
        self.assertIn(('v4.43', 'Dicionário Oficial'), module.METRICAS)
        self.assertIn(('34', 'Movimentos no Dicionário'), module.METRICAS)
        self.assertIn(('14–18/12', 'Período'), module.METRICAS)
        self.assertEqual(len(module.FATOS), 7)
        self.assertEqual(len(module.OBSERVACOES), 3)

    def test_texto_aprovado_integral(self):
        module = load_generator()
        self.assertEqual(module.FATOS, APPROVED['facts'])
        self.assertEqual(module.OBSERVACOES, [m['titulo'] + ': ' + m['resumo'] for m in APPROVED['movements']])
        self.assertNotRegex(SOURCE.read_text(encoding='utf-8'), r'http|notas_privadas|@|fonte')

    def test_identidade(self):
        module = load_generator()
        self.assertTrue(module.LOGO_PATH.endswith('grupo_csv_logo_negative.png'))
        self.assertTrue(Path(module.LOGO_PATH).is_file())
        self.assertEqual(module.CSV_BLUE, (25, 99, 150))
        self.assertEqual(module.CSV_GREEN, (45, 191, 127))

    def test_escopo_e_ressalvas(self):
        module = load_generator()
        text = ' '.join(f['titulo'] + ' ' + f['resumo'] for f in module.FATOS) + ' '.join(module.OBSERVACOES)
        for required in ('navegação', 'Sapien Consultoria em Saúde', 'prevista', 'apuração', '2iM', 'Unihealth GV', 'Gerenciamento de Casos Especiais', 'Unimed Governador Valadares'):
            self.assertIn(required.casefold(), text.casefold())
        self.assertNotRegex(text, re.compile(r'Serpa Braz|CMS-CSV|Compass|Cloudflare|OpenClaw|Extensio|GitHub|Manus|Inteligência Artificial|Rastreabilidade\s*—\s*Não Integra|\ufffd', re.I))

    def test_a4_unico_conteudo_legivel(self):
        module = load_generator()
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / 'Signal_S51_2026.pdf'
            module.build_signal_pdf(str(output))
            reader = PdfReader(output)
            self.assertEqual(len(reader.pages), 1)
            page = reader.pages[0]
            self.assertAlmostEqual(float(page.mediabox.width), 595.28, delta=1)
            self.assertAlmostEqual(float(page.mediabox.height), 841.89, delta=1)
            text = re.sub(r'\s+', ' ', page.extract_text())
            for required in ('S51/2026', 'v4.43', 'Página 1'):
                self.assertIn(required, text)
            for fact in APPROVED['facts']:
                self.assertIn(re.sub(r'\s+', ' ', fact['titulo']), text)
                self.assertIn(re.sub(r'\s+', ' ', fact['resumo']), text)
            for movement in APPROVED['movements']:
                self.assertIn(re.sub(r'\s+', ' ', movement['titulo']), text)
                self.assertIn(re.sub(r'\s+', ' ', movement['resumo']), text)
            blocks = []
            page.extract_text(visitor_text=lambda t, cm, tm, font, size: blocks.append((t, size)))
            body = [size for t, size in blocks if any(x in t for x in ('pendências', 'por internação', 'Superintendência', 'documentação'))]
            self.assertTrue(body)
            self.assertGreaterEqual(min(body), 9.0)
            fonts = page['/Resources']['/Font'].get_object()
            embedded = []
            for font in fonts.values():
                for descendant in font.get_object().get('/DescendantFonts', []):
                    descriptor = descendant.get_object()['/FontDescriptor'].get_object()
                    self.assertIn('/FontFile2', descriptor)
                    embedded.append(str(descriptor['/FontName']))
            self.assertEqual(len(embedded), 3)
            self.assertTrue(all('Inter' in name for name in embedded))

    def test_cards_sem_extravasamento(self):
        module = load_generator()
        pdf = module.SignalPDF()
        pdf.add_page()
        for i, fact in enumerate(APPROVED['facts']):
            width = (pdf.w - 27) / 2 if i < 6 else pdf.w - 24
            height = module.CARD_HEIGHT if i < 6 else module.LAST_HEIGHT
            pdf.draw_fact_card(fact, 12, 70, width, height)
            self.assertLessEqual(pdf.get_y(), 70 + height - 1)

    def test_espelhamento(self):
        root = HERE.parents[1]
        rel = Path('signal/edicoes/2026/S51')
        for file in ['signal.md', 'index.md', 'metadata.yml', 'Signal_S51_2026.pdf', 'assets/Signal_S51_2026.pdf']:
            self.assertTrue((root / rel / file).is_file(), file)
            self.assertEqual((root / rel / file).read_bytes(), (root / 'docs' / rel / file).read_bytes())
        text = (root / rel / 'signal.md').read_text(encoding='utf-8')
        for f in APPROVED['facts']:
            self.assertIn(f['resumo'], text)


if __name__ == '__main__':
    unittest.main()
