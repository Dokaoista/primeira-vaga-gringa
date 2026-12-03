#!/usr/bin/env python3
"""Funil da busca: lê o tracker.csv e aponta onde a pessoa está travando.

O mercado raramente dá feedback ao recusar. O funil é o feedback: mostra a conversão
de cada etapa, as fontes que funcionam, oportunidades paradas e o gargalo provável.

Uso:
  python3 scripts/funil.py perfis/<slug>/tracker.csv [--hoje AAAA-MM-DD] [--ghost-dias 21] [--json]

Colunas esperadas (cabeçalho de templates/tracker.csv):
  data_aplicacao, empresa, cargo, pais, rota, origem, fonte, link, etapa, status,
  ultima_atualizacao, proximo_passo, salario, notas
etapa  = prospect | aplicado | resposta | screen | tecnica | final | oferta | aceita (a mais avançada)
status = ativo | rejeitado | sem_resposta | desisti | aceito
origem = outbound | inbound | indicacao
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta

ETAPAS = ["aplicado", "resposta", "screen", "tecnica", "final", "oferta", "aceita"]
NOME = {
    "aplicado": "Aplicado/contato",
    "resposta": "Resposta positiva",
    "screen": "Screen/RH feito",
    "tecnica": "Técnica/case/gestor",
    "final": "Final",
    "oferta": "Oferta",
    "aceita": "Aceita",
}
SINONIMOS = {
    "candidatura": "aplicado", "applied": "aplicado", "aplicada": "aplicado",
    "triagem": "resposta", "contato": "resposta", "response": "resposta",
    "rh": "screen", "recruiter": "screen", "hr": "screen",
    "técnica": "tecnica", "tecnico": "tecnica", "técnico": "tecnica", "case": "tecnica", "technical": "tecnica", "gestor": "tecnica",
    "painel": "final", "onsite": "final",
    "offer": "oferta", "aceito": "aceita", "accepted": "aceita", "contratado": "aceita",
}

# Limiares heurísticos para sugerir o gargalo. Compare sempre com o histórico da pessoa.
REGRAS = [
    # (de, para, mínimo de amostra em 'de', taxa abaixo da qual é gargalo, diagnóstico, ação)
    ("aplicado", "resposta", 20, 0.05,
     "Poucas respostas às candidaturas: elegibilidade (local/visto/idioma), vaga desalinhada com a senioridade, currículo genérico ou fontes ruins.",
     "Rode ats_match nas últimas vagas, cheque bloqueios de elegibilidade, revise cargo-alvo e currículo base, aumente indicações."),
    ("resposta", "screen", 5, 0.5,
     "Respostas não viram conversa com recrutador: demora para responder, desencontro de expectativa/fuso, ou recrutador desistiu antes.",
     "Responda em até 24 h, deixe disponibilidade e fuso claros, alinhe pretensão e modalidade logo no primeiro contato."),
    ("screen", "tecnica", 5, 0.3,
     "Cai na conversa com recrutador/RH: pitch, idioma, pretensão salarial ou situação de visto/fuso mal comunicados.",
     "Mocks de recruiter screen (gringa-entrevista), revisar respostas sensíveis e pitch de 60–90 s."),
    ("tecnica", "final", 4, 0.3,
     "Cai na etapa técnica/case/gestor: profundidade, formato do teste de fora ou comunicação do raciocínio.",
     "Treino específico da trilha + mock técnico pensando em voz alta; debrief de cada etapa."),
    ("final", "oferta", 3, 0.4,
     "Chega à final e perde: comparação com outros candidatos, fit, referências ou expectativa.",
     "Histórias de maior impacto, referências preparadas, perguntas melhores para os entrevistadores."),
    ("oferta", "aceita", 2, 0.5,
     "Ofertas não fecham: faixa-alvo desalinhada ou negociação.",
     "Recalcule piso e faixa (gringa-oferta / oferta.py) e revise a estratégia de negociação."),
]


def parse_date(s: str | None) -> date | None:
    s = (s or "").strip()
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%Y/%m/%d"):
        try:
            return datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


def etapa_idx(e: str) -> int:
    e = (e or "").strip().lower()
    e = SINONIMOS.get(e, e)
    return ETAPAS.index(e) if e in ETAPAS else -1


def load(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf8") as f:
        rows = [{(k or "").strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]
    return [r for r in rows if any(r.values())]


def analisar(rows: list[dict], hoje: date, ghost_dias: int) -> dict:
    ativos = [r for r in rows if etapa_idx(r.get("etapa", "")) >= 0]
    prospects = len(rows) - len(ativos)

    # ghost: aplicado, ativo, sem atualização há mais que ghost_dias
    ghosts = []
    for r in ativos:
        st = r.get("status", "").lower() or "ativo"
        ref = parse_date(r.get("ultima_atualizacao")) or parse_date(r.get("data_aplicacao"))
        if st == "ativo" and etapa_idx(r["etapa"]) == 0 and ref and (hoje - ref).days > ghost_dias:
            ghosts.append(r)

    def alcancou(subset, etapa):
        i = ETAPAS.index(etapa)
        return sum(1 for r in subset if etapa_idx(r["etapa"]) >= i)

    outbound = [r for r in ativos if r.get("origem", "outbound").lower() in ("outbound", "indicacao", "indicação", "")]
    funil = [{"etapa": e, "nome": NOME[e], "n": alcancou(ativos, e)} for e in ETAPAS]
    for k in range(1, len(funil)):
        prev = funil[k - 1]["n"]
        funil[k]["conv"] = round(funil[k]["n"] / prev, 2) if prev else None

    # taxa de resposta só para o que a pessoa iniciou (inbound já começa respondido)
    resp_out = {
        "aplicadas": len(outbound),
        "respostas": alcancou(outbound, "resposta"),
    }
    resp_out["taxa"] = round(resp_out["respostas"] / resp_out["aplicadas"], 3) if resp_out["aplicadas"] else None

    por_origem = {}
    for o in ("outbound", "indicacao", "inbound"):
        sub = [r for r in ativos if (r.get("origem") or "outbound").lower().replace("ç", "c") == o]
        if sub:
            por_origem[o] = {"n": len(sub), "screen+": alcancou(sub, "screen"), "oferta+": alcancou(sub, "oferta")}

    fontes = defaultdict(lambda: {"n": 0, "resposta+": 0})
    for r in outbound:
        f = r.get("fonte") or "(sem fonte)"
        fontes[f]["n"] += 1
        fontes[f]["resposta+"] += int(etapa_idx(r["etapa"]) >= 1)
    fontes_l = sorted(
        ({"fonte": k, **v, "taxa": round(v["resposta+"] / v["n"], 2)} for k, v in fontes.items()),
        key=lambda x: (-x["resposta+"], -x["n"]),
    )

    # inbound por semana nas últimas 4 semanas
    inicio = hoje - timedelta(days=28)
    inbound_4s = sum(
        1 for r in ativos
        if (r.get("origem") or "").lower() == "inbound" and (d := parse_date(r.get("data_aplicacao"))) and d >= inicio
    )

    # ritmo: candidaturas iniciadas nas últimas 4 semanas
    ritmo_4s = sum(1 for r in outbound if (d := parse_date(r.get("data_aplicacao"))) and d >= inicio)

    parados = []
    for r in ativos:
        st = (r.get("status") or "ativo").lower()
        ref = parse_date(r.get("ultima_atualizacao")) or parse_date(r.get("data_aplicacao"))
        if st == "ativo" and etapa_idx(r["etapa"]) >= 1 and ref and (hoje - ref).days >= 7:
            parados.append({"empresa": r.get("empresa"), "cargo": r.get("cargo"), "etapa": r.get("etapa"), "dias": (hoje - ref).days, "proximo_passo": r.get("proximo_passo")})

    status = Counter((r.get("status") or "ativo").lower() for r in ativos)
    sem_resposta = status.get("sem_resposta", 0) + len(ghosts)

    insights = []
    for fo in fontes_l:
        if fo["n"] >= 10 and fo["resposta+"] == 0:
            insights.append(f"Fonte '{fo['fonte']}': {fo['n']} candidaturas e nenhuma resposta — mude a forma de usar (adaptar CV, indicação, filtros de elegibilidade) ou reduza.")
    def taxa_resp(origem):
        sub = [r for r in ativos if (r.get("origem") or "outbound").lower().replace("ç", "c") == origem]
        return (alcancou(sub, "resposta") / len(sub), len(sub)) if sub else (None, 0)
    t_ind, n_ind = taxa_resp("indicacao")
    t_out, n_out = taxa_resp("outbound")
    if t_ind is not None and n_ind >= 2 and t_out is not None and n_out >= 10 and t_ind > max(2 * t_out, 0.2):
        insights.append(f"Indicação responde {round(100 * t_ind)}% vs {round(100 * t_out)}% da candidatura fria: aumente as mensagens de networking/indicação.")

    gargalos = []
    n_por = {f["etapa"]: f["n"] for f in funil}
    for de, para, minimo, limiar, diag, acao in REGRAS:
        base = resp_out["aplicadas"] if de == "aplicado" else n_por[de]
        chegou = resp_out["respostas"] if de == "aplicado" else n_por[para]
        if base >= minimo:
            taxa = chegou / base if base else 0
            if taxa < limiar:
                gargalos.append({"trecho": f"{NOME[de]} → {NOME[para]}", "taxa": round(taxa, 2), "amostra": base, "diagnostico": diag, "acao": acao})
    # o primeiro gargalo do funil é o que mais importa
    amostra_pequena = len(outbound) < 15 and n_por["screen"] < 5

    return {
        "total": len(ativos), "prospects": prospects, "funil": funil, "resposta_outbound": resp_out,
        "por_origem": por_origem, "fontes": fontes_l, "inbound_ultimas_4_semanas": inbound_4s,
        "candidaturas_ultimas_4_semanas": ritmo_4s, "ghost": len(ghosts), "sem_resposta": sem_resposta, "insights": insights, "parados": parados,
        "status": dict(status), "gargalos": gargalos, "amostra_pequena": amostra_pequena,
    }


def pct(x):
    return "—" if x is None else f"{round(100 * x)}%"


def imprimir(a: dict, hoje: date) -> None:
    print(f"# Funil da busca — {hoje.isoformat()}\n")
    print(f"Oportunidades: **{a['total']}** (+{a['prospects']} prospects não aplicados) · "
          f"candidaturas nas últimas 4 semanas: **{a['candidaturas_ultimas_4_semanas']}** · "
          f"contatos inbound nas últimas 4 semanas: **{a['inbound_ultimas_4_semanas']}** "
          f"(~{a['inbound_ultimas_4_semanas'] / 4:.1f}/semana)\n")
    print("| Etapa | Alcançaram | Conversão da etapa anterior |")
    print("|---|---|---|")
    for f in a["funil"]:
        print(f"| {f['nome']} | {f['n']} | {pct(f.get('conv'))} |")
    r = a["resposta_outbound"]
    print(f"\nTaxa de resposta das candidaturas iniciadas por você (outbound + indicação): "
          f"**{pct(r['taxa'])}** ({r['respostas']}/{r['aplicadas']}). Sem resposta: {a['sem_resposta']} "
          f"(das quais {a['ghost']} ainda marcadas como ativas — atualize para sem_resposta).")

    if a["por_origem"]:
        print("\n**Por origem:** " + " · ".join(
            f"{k}: {v['n']} (screen+ {v['screen+']}, oferta+ {v['oferta+']})" for k, v in a["por_origem"].items()))
    if a["fontes"]:
        print("\n**Fontes (outbound):**\n")
        print("| Fonte | Candidaturas | Com resposta | Taxa |")
        print("|---|---|---|---|")
        for f in a["fontes"][:8]:
            print(f"| {f['fonte']} | {f['n']} | {f['resposta+']} | {pct(f['taxa'])} |")
    if a["parados"]:
        print("\n**Parados há 7+ dias (fazer follow-up):**")
        for p in sorted(a["parados"], key=lambda x: -x["dias"]):
            print(f"- {p['empresa']} — {p['cargo']} ({p['etapa']}, {p['dias']} dias){' → ' + p['proximo_passo'] if p['proximo_passo'] else ''}")

    print("\n## Diagnóstico\n")
    if a["amostra_pequena"]:
        print("- Amostra pequena (< 15 candidaturas e < 5 conversas com recrutador): ainda não dá para concluir. "
              "Mantenha o ritmo de candidaturas direcionadas e registre tudo.")
    if a["gargalos"]:
        g = a["gargalos"][0]
        print(f"- **Gargalo principal: {g['trecho']}** — {pct(g['taxa'])} (amostra {g['amostra']}).")
        print(f"  - Provável: {g['diagnostico']}")
        print(f"  - Ação: {g['acao']}")
        for g in a["gargalos"][1:]:
            print(f"- Também abaixo do esperado: {g['trecho']} — {pct(g['taxa'])} (amostra {g['amostra']}).")
    elif not a["amostra_pequena"]:
        print("- Nenhuma etapa abaixo dos limiares heurísticos. Aumente o volume direcionado nas fontes que mais respondem.")
    for i in a["insights"]:
        print(f"- {i}")
    if a["inbound_ultimas_4_semanas"] == 0 and a["total"] >= 10:
        print("- Nenhum contato inbound em 4 semanas: revise o posicionamento no LinkedIn (gringa-linkedin).")
    print("\n> Limiares são heurísticos; compare com a sua própria evolução semana a semana.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tracker")
    ap.add_argument("--hoje", help="data de referência AAAA-MM-DD (padrão: hoje)")
    ap.add_argument("--ghost-dias", type=int, default=21)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    hoje = parse_date(a.hoje) if a.hoje else date.today()
    try:
        rows = load(a.tracker)
    except FileNotFoundError:
        sys.exit(f"tracker não encontrado: {a.tracker}")
    res = analisar(rows, hoje, a.ghost_dias)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=2, default=str))
    else:
        imprimir(res, hoje)


if __name__ == "__main__":
    main()
