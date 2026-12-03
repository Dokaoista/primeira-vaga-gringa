#!/usr/bin/env python3
"""Compara um currículo com uma descrição de vaga.

Mostra:
  1. Sinais de elegibilidade da vaga (local, autorização de trabalho/visto, idioma,
     licença, anos de experiência, tipo de contrato) — leia isto antes de aplicar.
  2. Cobertura de palavras-chave: termos importantes da vaga presentes e ausentes no currículo.

Uso:
  python3 scripts/ats_match.py curriculo.md vaga.txt [--top 40] [--json]

Aceita .md, .txt e .docx (texto extraído sem dependências). Para PDF, usa `pdftotext`
se estiver instalado. Só biblioteca padrão. A pontuação é uma heurística: serve para
achar lacunas, não para "passar no ATS". Nunca adicione um termo que a pessoa não domina.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import zipfile
from collections import Counter
from pathlib import Path

STOP_EN = set("""
a about above after again against all also am an and any are as at be because been before being below
between both but by can could did do does doing down during each either etc every few for from further
had has have having he her here hers him his how i if in into is it its itself just least less let like
made make many may me might more most much must my no nor not now of off on once one only or other our
ours out over own per please plus same she should since so some such than that the their theirs them
then there these they this those through to too under until up upon us very via was we were what when
where whether which while who whom whose why will with within without would yet you your yours yourself
able ability across actively additional apply applicants applying around based benefits best better big
bring building candidate candidates career closely collaborate collaborating company competitive
compensation day days deliver driven drive eager e.g ensure environment equal etc excellent excited
experience experienced fast following full get great grow growing help high highly hire hiring ideal
impact including individual join joining key know knowledge level looking love members mission month
months new nice opportunity opportunities other part passion passionate people perks plus position
preferred proven provide quality related required requirement requirements responsibilities responsible
role roles salary seeking self skills solid strong success successful support team teams time today
together tools top understanding use using valued want way ways well what who will work working world
year years you'll you're we're we've it's i.e strongly bonus must-have nice-to-have plus+ week weeks
north south americas america latam emea apac eastern western pacific central mountain hour hours overlap
overlapping zone zones timezone timezones comfortable showing offer offers offering based position positions
contractor contract remote hybrid onsite clear own owning lead leading evolve contribute contributing partner
partnering run running written verbal end-to-end end minimum least asynchronous asynchronously sponsorship visa
""".split())

STOP_PT = set("""
a ao aos as até com como da das de dela dele deles demais depois do dos e ela ele eles em entre era
essa esse esta este eu foi for há isso isto já la lhe mais mas me mesmo meu minha muito na nas nem no
nos nossa nosso num numa o os ou para pela pelas pelo pelos por qual quando que quem se sem ser seu sua
são também te tem ter um uma umas uns você vocês vaga vagas experiência empresa equipe time área
conhecimento conhecimentos atuação atuar requisitos desejável diferencial diferenciais anos sobre
""".split())

STOP = STOP_EN | STOP_PT

REQ_HEADINGS = re.compile(
    r"(requirements?|qualifications?|must[- ]have|what you('ll)? (bring|need)|you (have|bring)|"
    r"who you are|skills|nice[- ]to[- ]have|preferred|about you|requisitos|qualificaç)",
    re.I,
)

LANGS = (
    "english|german|deutsch|dutch|french|spanish|portuguese|italian|japanese|mandarin|"
    "swedish|danish|norwegian|finnish|polish"
)

ELIGIBILITY = [
    ("local", r"\b(must|need to|required to|should)\s+(be\s+)?(located|based|resid(e|ing)|live|living)\s+in\b[^.\n]{0,60}"),
    ("local", r"\b(remote|work from)\s*[-–(]?\s*(us|usa|u\.s\.|united states|uk|eu|europe|canada)\s*(only|based)?\b[^.\n]{0,40}"),
    ("local", r"\b(us|usa|u\.s\.|uk|eu|canada)[- ]only\b"),
    ("local", r"\bwithin (the )?(us|usa|united states|uk|eu|european union|emea|canada)\b[^.\n]{0,40}"),
    ("local", r"\b(on[- ]?site|in[- ]office|hybrid)\b[^.\n]{0,60}"),
    ("fuso", r"\b(overlap|overlapping|aligned with|during)\b[^.\n]{0,30}\b(est|edt|pst|pdt|cst|cet|cest|gmt|utc|bst|et|pt)\b[^.\n]{0,30}"),
    ("fuso", r"\btime ?zones?\b[^.\n]{0,60}"),
    ("visto", r"\b(not|unable to|cannot|can't|won't|will not|do not|does not)\s+(offer\s+|provide\s+|support\s+)?(visa\s+|work\s+)?sponsor(ship)?\b[^.\n]{0,40}"),
    ("visto", r"\bno\s+(visa\s+)?sponsorship\b[^.\n]{0,40}"),
    ("visto", r"\bvisa sponsorship\b[^.\n]{0,60}"),
    ("visto", r"\b(authori[sz]ed|eligible|legally (able|authori[sz]ed)) to work\b[^.\n]{0,60}"),
    ("visto", r"\b(right to work|work authori[sz]ation|work permit)\b[^.\n]{0,60}"),
    ("visto", r"\b(security clearance|citizenship (is )?required|us citizens?( only)?|green card)\b[^.\n]{0,40}"),
    ("idioma", rf"\b(fluent|fluency|native|proficient|proficiency|business[- ]level)\b[^.\n]{{0,20}}\b({LANGS})\b[^.\n]{{0,30}}"),
    ("idioma", rf"\b({LANGS})\b[^.\n]{{0,25}}\b(required|mandatory|is a must|must|fluent|native|c1|c2|b2)\b[^.\n]{{0,20}}"),
    ("licenca", r"\b(licen[cs]ed|licen[cs]e|registration with|registered with|board[- ]certified|chartered|certified public accountant|cpa|acca|nmc|nmbi|ahpra|nclex|pe license|professional engineer)\b[^.\n]{0,50}"),
    ("anos", r"\b\d{1,2}\s*\+?\s*(?:-|–|to)?\s*\d{0,2}\s*\+?\s*years?\b[^.\n]{0,60}"),
    ("contrato", r"\b(contractor|independent contractor|contract[- ]to[- ]hire|freelance|full[- ]time employee|w-?2|1099|b2b contract|employer of record|eor|fixed[- ]term)\b[^.\n]{0,40}"),
]

ROTULO = {
    "local": "Localização",
    "fuso": "Fuso horário",
    "visto": "Autorização de trabalho / visto",
    "idioma": "Idioma",
    "licenca": "Licença / registro profissional",
    "anos": "Anos de experiência",
    "contrato": "Tipo de contrato",
}

SEG = re.compile(r"[,;:()\[\]•|]|\s[-–]\s|\.\s")
TOKEN = re.compile(r"[a-zà-ú0-9][a-zà-ú0-9+#./-]*[a-zà-ú0-9+#]|[a-zà-ú0-9]", re.I)


def read_text(path: str) -> str:
    p = Path(path)
    if not p.exists():
        sys.exit(f"arquivo não encontrado: {path}")
    suf = p.suffix.lower()
    if suf == ".docx":
        with zipfile.ZipFile(p) as z:
            xml = z.read("word/document.xml").decode("utf8", "ignore")
        xml = re.sub(r"</w:p>", "\n", xml)
        return re.sub(r"<[^>]+>", "", xml)
    if suf == ".pdf":
        if not shutil.which("pdftotext"):
            sys.exit("PDF requer `pdftotext` (poppler). Converta para .txt/.docx ou instale o poppler.")
        return subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True).stdout
    return p.read_text(encoding="utf8", errors="ignore")


def tokens(text: str) -> list[str]:
    out = []
    for t in TOKEN.findall(text):
        t = t.lower().strip(".-/")
        if t:
            out.append(t)
    return out


def norm(t: str) -> str:
    """Normalização leve para casar plural simples (apis/api, dashboards/dashboard)."""
    if len(t) > 4 and t.endswith("ies"):
        return t[:-3] + "y"
    if len(t) > 3 and t.endswith("s") and not t.endswith(("ss", "us", "is")):
        return t[:-1]
    return t


def is_term(t: str) -> bool:
    if t in STOP or len(t) < 2:
        return False
    return not re.fullmatch(r"[\d+.,%/-]+", t)  # números soltos ("4+", "2026") não são competência


def requirement_lines(jd: str) -> set[int]:
    """Índices das linhas que estão em seções de requisitos."""
    idx, inside = set(), False
    for i, line in enumerate(jd.splitlines()):
        s = line.strip()
        heading = len(s) < 60 and (s.endswith(":") or s.startswith("#") or s.isupper() or REQ_HEADINGS.match(s.lstrip("#* ")))
        if heading:
            inside = bool(REQ_HEADINGS.search(s))
            continue
        if inside:
            idx.add(i)
    return idx


def extract_terms(jd: str, top: int) -> list[tuple[str, float]]:
    req = requirement_lines(jd)
    scores: Counter = Counter()
    display: dict[str, str] = {}
    for i, line in enumerate(jd.splitlines()):
        weight = 2.0 if i in req else 1.0
        raw = TOKEN.findall(line)
        toks = [t.lower().strip(".-/") for t in raw]
        for j, t in enumerate(toks):
            if not is_term(t):
                continue
            boost = 1.5 if (raw[j][:1].isupper() and j > 0) or any(c in t for c in "+#.") or raw[j].isupper() else 1.0
            key = norm(t)
            scores[key] += weight * boost
            display.setdefault(key, t)
        # n-gramas só dentro do mesmo trecho (não atravessam vírgula, dois-pontos, parênteses)
        segs = [[t.lower().strip(".-/") for t in TOKEN.findall(seg)] for seg in SEG.split(line)]
        for n in (2, 3):
            for seg in segs:
                for j in range(len(seg) - n + 1):
                    gram = seg[j : j + n]
                    if not (is_term(gram[0]) and is_term(gram[-1])):
                        continue
                    if any(g in {"and", "or", "e", "ou", "with", "com"} for g in gram):
                        continue
                    key = " ".join(norm(g) for g in gram)
                    scores[key] += weight * 0.9
                    display.setdefault(key, " ".join(gram))
    # limiares: unigrama 1.5; bigrama 1.8 (requisito ou repetido); trigrama só se repetido
    limiar = {1: 1.5, 2: 1.8, 3: 3.0}
    cands = []
    for key, sc in scores.items():
        n = key.count(" ") + 1
        if sc >= limiar[n]:
            # frases ganham um pequeno bônus para aparecer antes das palavras que as compõem
            cands.append((display[key], key, sc, sc * (1.25 if n > 1 else 1.0), n))
    cands.sort(key=lambda x: -x[3])
    chosen, chosen_keys, covered = [], [], set()
    for disp, key, sc, _, n in cands:
        if n == 1 and key in covered and sc < 4:
            continue  # já representado por uma frase escolhida
        if n > 1 and any(c in key or key in c for c in chosen_keys if " " in c):
            continue  # sobreposição com frase já escolhida
        chosen.append((disp, round(sc, 1)))
        chosen_keys.append(key)
        if n > 1:
            covered.update(key.split())
        if len(chosen) >= top:
            break
    return chosen


def present(term: str, cv_norm_text: str) -> bool:
    key = " ".join(norm(t) for t in tokens(term))
    return re.search(rf"(?<![a-z0-9]){re.escape(key)}(?![a-z0-9])", cv_norm_text) is not None


def eligibility(jd: str) -> list[dict]:
    found, seen = [], set()
    flat = re.sub(r"[ \t]+", " ", jd)
    for kind, pat in ELIGIBILITY:
        for m in re.finditer(pat, flat, re.I):
            snippet = m.group(0).strip(" ,;:-")
            if any(snippet.lower() in f["trecho"].lower() or f["trecho"].lower() in snippet.lower() for f in found if f["tipo"] == kind):
                continue
            k = (kind, snippet.lower()[:40])
            if k in seen:
                continue
            seen.add(k)
            found.append({"tipo": kind, "rotulo": ROTULO[kind], "trecho": snippet})
    return found


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cv")
    ap.add_argument("vaga")
    ap.add_argument("--top", type=int, default=40)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()

    cv, jd = read_text(a.cv), read_text(a.vaga)
    cv_norm = " ".join(norm(t) for t in tokens(cv))
    terms = extract_terms(jd, a.top)
    hits = [(t, s) for t, s in terms if present(t, cv_norm)]
    miss = [(t, s) for t, s in terms if not present(t, cv_norm)]
    total = sum(s for _, s in terms) or 1
    score = round(100 * sum(s for _, s in hits) / total)
    flags = eligibility(jd)

    if a.json:
        print(json.dumps({"cobertura_pct": score, "presentes": hits, "ausentes": miss, "elegibilidade": flags}, ensure_ascii=False, indent=2))
        return

    print(f"# ATS match — {Path(a.cv).name} × {Path(a.vaga).name}\n")
    print("## 1. Sinais de elegibilidade (leia antes de aplicar)\n")
    if flags:
        for f in flags:
            print(f"- **{f['rotulo']}:** \"{f['trecho']}\"")
        print("\n> Confirme se a pessoa atende cada item. Bloqueio real (local, visto, licença, idioma) pesa mais que qualquer palavra-chave.")
    else:
        print("- Nenhum sinal explícito encontrado. Leia a vaga inteira mesmo assim.")
    print(f"\n## 2. Cobertura de palavras-chave: {score}% (ponderada)\n")
    print("**Ausentes no currículo (mais importantes primeiro):**")
    print(", ".join(t for t, _ in miss) or "—")
    print("\n**Presentes:**")
    print(", ".join(t for t, _ in hits) or "—")
    print("\n> Inclua um termo ausente só se a pessoa realmente tem a experiência — use a grafia da vaga.")
    print("> Heurística: a lista pode trazer termos genéricos; ignore o que não for competência real.")


if __name__ == "__main__":
    main()
