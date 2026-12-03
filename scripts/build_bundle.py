#!/usr/bin/env python3
"""Gera o pacote para usar sem terminal (ChatGPT Projects/GPTs, Claude Projects, Gemini Gems).

Saída em dist/:
  instrucoes-chat.md               -> cole no campo de instruções do projeto/GPT/Gem
  01-metodo.md ... 05-modelos.md   -> envie como arquivos de conhecimento

Uso:
  python3 scripts/build_bundle.py          # gera/atualiza dist/
  python3 scripts/build_bundle.py --check  # falha se dist/ estiver desatualizado (CI)
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
LIMITE_INSTRUCOES = 8000  # limite comum de caracteres do campo de instruções

ORDEM_SKILLS = [
    "gringa-diagnostico", "gringa-linkedin", "gringa-curriculo", "gringa-busca",
    "gringa-entrevista", "gringa-idiomas", "gringa-oferta", "gringa-checkin",
]

NOTA_CHAT = (
    "> Versão para chat (sem terminal): onde o texto mandar rodar `scripts/*.py`, faça a análise\n"
    "> equivalente à mão (ver instruções). Onde mandar gravar em `perfis/<slug>/`, entregue o arquivo\n"
    "> atualizado em bloco de código para a pessoa salvar. Caminhos `knowledge/...` correspondem\n"
    "> aos arquivos 02-, 03- e 04- anexados.\n"
)


def strip_frontmatter(text: str) -> tuple[dict, str]:
    meta = {}
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            for line in text[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            text = text[end + 4 :].lstrip("\n")
    return meta, text


def demote(text: str, levels: int = 1) -> str:
    """Rebaixa títulos markdown para caber dentro de um documento maior."""
    out, in_code = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if not in_code and re.match(r"^#{1,5} ", line):
            line = "#" * levels + line
        out.append(line)
    return "\n".join(out)


def section(path: Path, levels: int = 1) -> str:
    _, body = strip_frontmatter(path.read_text(encoding="utf8"))
    body = re.sub(r"^> \*\*Caminhos:\*\*.*?(?:\n>.*)*\n", "", body, flags=re.M)
    return demote(body.strip(), levels) + "\n"


def build() -> dict[str, str]:
    files: dict[str, str] = {}
    instr = (ROOT / "docs" / "chat-instrucoes.md").read_text(encoding="utf8").strip() + "\n"
    if len(instr) > LIMITE_INSTRUCOES:
        sys.exit(f"docs/chat-instrucoes.md tem {len(instr)} caracteres (limite {LIMITE_INSTRUCOES}).")
    files["instrucoes-chat.md"] = instr

    metodo = ["# primeira-vaga-gringa — método completo\n", NOTA_CHAT, section(ROOT / "AGENTS.md")]
    for name in ORDEM_SKILLS:
        metodo.append(section(ROOT / "skills" / name / "SKILL.md"))
        refs = ROOT / "skills" / name / "references"
        if refs.is_dir():
            for ref in sorted(refs.glob("*.md")):
                metodo.append(section(ref, 2))
    files["01-metodo.md"] = "\n---\n\n".join(metodo)

    geral = ["# Rotas, negociação, Brasil (PJ/impostos/câmbio) e golpes\n"]
    for name in ("rotas", "negociacao", "brasil-pj-impostos", "golpes"):
        geral.append(section(ROOT / "knowledge" / f"{name}.md"))
    files["02-rotas-negociacao-impostos.md"] = "\n---\n\n".join(geral)

    for out, folder, title in (("03-paises.md", "paises", "Países"), ("04-trilhas.md", "trilhas", "Trilhas (áreas profissionais)")):
        parts = [f"# {title}\n"]
        for p in sorted((ROOT / "knowledge" / folder).glob("*.md")):
            if p.name.startswith("_"):
                continue
            parts.append(section(p))
        files[out] = "\n---\n\n".join(parts)

    modelos = ["# Modelos\n"]
    for p in sorted((ROOT / "templates").iterdir()):
        if p.suffix == ".md":
            modelos.append(f"## Modelo: {p.name}\n\n````markdown\n{p.read_text(encoding='utf8').strip()}\n````\n")
        elif p.suffix in (".csv", ".json"):
            lang = p.suffix[1:]
            modelos.append(f"## Modelo: {p.name}\n\n```{lang}\n{p.read_text(encoding='utf8').strip()}\n```\n")
    files["05-modelos.md"] = "\n".join(modelos)
    return files


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    files = build()
    if a.check:
        stale = [n for n, c in files.items() if not (DIST / n).exists() or (DIST / n).read_text(encoding="utf8") != c]
        if stale:
            sys.exit("dist/ desatualizado: " + ", ".join(stale) + " — rode python3 scripts/build_bundle.py")
        print("dist/ em dia")
        return
    DIST.mkdir(exist_ok=True)
    for n, c in files.items():
        (DIST / n).write_text(c, encoding="utf8")
        print(f"dist/{n}: {len(c):,} caracteres")


if __name__ == "__main__":
    main()
