"""Testes do projeto primeira-vaga-gringa (só biblioteca padrão): python3 -m unittest discover -s tests -v"""
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ANA = ROOT / "perfis" / "exemplo-ana-ux"
sys.path.insert(0, str(ROOT / "scripts"))

import ats_match  # noqa: E402
import funil  # noqa: E402


def run(*args):
    return subprocess.run([sys.executable, *args], capture_output=True, text=True, cwd=ROOT, check=True).stdout


class TestATS(unittest.TestCase):
    def test_eligibility_flags(self):
        jd = (ANA / "curriculos/vagas/northwind-product-designer.txt").read_text()
        kinds = {f["tipo"] for f in ats_match.eligibility(jd)}
        self.assertTrue({"local", "fuso", "visto", "anos", "contrato"} <= kinds)
        trechos = " ".join(f["trecho"].lower() for f in ats_match.eligibility(jd))
        self.assertIn("do not offer visa sponsorship", trechos)

    def test_more_patterns(self):
        jd = "Must be located in the US. Fluent German is required. Active NMC registration required. No sponsorship."
        kinds = {f["tipo"] for f in ats_match.eligibility(jd)}
        self.assertTrue({"local", "idioma", "licenca", "visto"} <= kinds)

    def test_keywords(self):
        out = json.loads(run("scripts/ats_match.py", str(ANA / "curriculos/eua-base.md"),
                             str(ANA / "curriculos/vagas/northwind-product-designer.txt"), "--json"))
        ausentes = {t for t, _ in out["ausentes"]}
        presentes = {t for t, _ in out["presentes"]}
        self.assertIn("mixpanel", ausentes)
        self.assertIn("figma", presentes)
        self.assertNotIn("north", ausentes | presentes)  # ruído filtrado
        self.assertTrue(0 < out["cobertura_pct"] < 100)


class TestFunil(unittest.TestCase):
    def test_gargalo_screen(self):
        rows = funil.load(str(ANA / "tracker.csv"))
        a = funil.analisar(rows, funil.parse_date("2026-12-03"), 21)
        self.assertEqual(a["total"], 30)
        self.assertTrue(a["gargalos"])
        self.assertTrue(a["gargalos"][0]["trecho"].startswith("Screen"))
        self.assertTrue(any("Indicação responde" in i for i in a["insights"]))

    def test_amostra_pequena(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write((ROOT / "templates/tracker.csv").read_text())
            f.write("2026-11-01,X,Y,EUA,R1,outbound,LinkedIn,,aplicado,ativo,2026-11-01,,,\n")
        a = funil.analisar(funil.load(f.name), funil.parse_date("2026-11-05"), 21)
        self.assertTrue(a["amostra_pequena"])
        self.assertFalse(a["gargalos"])


class TestOferta(unittest.TestCase):
    def test_template(self):
        out = json.loads(run("scripts/oferta.py", "templates/ofertas.json", "--json"))
        atual = out["atual"]["liquido_anual_brl"]
        self.assertAlmostEqual(atual, 136800, delta=1)
        a = out["ofertas"][0]
        self.assertAlmostEqual(a["liquido_anual_brl"], 226826, delta=2)
        self.assertAlmostEqual(a["piso_base_mensal_empate"], 2845, delta=2)
        self.assertEqual(out["ofertas"][2]["tipo"], "local")


class TestEstrutura(unittest.TestCase):
    def test_skills_frontmatter(self):
        for p in (ROOT / "skills").glob("*/SKILL.md"):
            s = p.read_text()
            name = re.search(r"^name: (.+)$", s, re.M).group(1).strip()
            desc = re.search(r"^description: (.+)$", s, re.M).group(1).strip()
            self.assertEqual(name, p.parent.name, p)
            self.assertRegex(name, r"^[a-z0-9]+(-[a-z0-9]+)*$")
            self.assertLessEqual(len(desc), 1024, p)

    def test_knowledge_frontmatter_e_secoes(self):
        for folder, secoes in (("paises", ["## Rotas de entrada", "## Currículo", "## Fontes oficiais"]),
                               ("trilhas", ["## Viabilidade por rota", "## Credenciais e regulamentação", "## Fontes"])):
            for p in (ROOT / "knowledge" / folder).glob("*.md"):
                s = p.read_text()
                self.assertTrue(s.startswith("---\n"), p)
                self.assertIn("atualizado_em:", s.split("---")[1], p)
                if p.name.startswith("_") or p.name == "uniao-europeia.md":
                    continue
                for sec in secoes:
                    self.assertIn(sec, s, f"{p.name}: falta {sec}")

    def test_referencias_internas_existem(self):
        pattern = re.compile(r"`((?:knowledge|templates|scripts|skills|docs)/[\w./-]+\.(?:md|py|csv|json))`")
        faltando = []
        for p in list(ROOT.glob("*.md")) + list((ROOT / "skills").rglob("*.md")) + list((ROOT / "knowledge").rglob("*.md")):
            for ref in pattern.findall(p.read_text()):
                if "<" in ref:
                    continue
                if not (ROOT / ref).exists():
                    faltando.append(f"{p.relative_to(ROOT)} -> {ref}")
        self.assertEqual(faltando, [])

    def test_bundle_em_dia(self):
        run("scripts/build_bundle.py", "--check")


if __name__ == "__main__":
    unittest.main()
