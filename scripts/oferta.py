#!/usr/bin/env python3
"""Compara ofertas internacionais com o emprego atual, em BRL, e calcula o piso.

ESTIMATIVA. Impostos, câmbio e custos são parâmetros que a própria pessoa informa
(idealmente validados com contador). O script só faz a conta de forma consistente.

Uso:
  python3 scripts/oferta.py perfis/<slug>/ofertas/ofertas.json [--json]

Formato: veja templates/ofertas.json. Tipos suportados:
  clt         CLT no Brasil (inclusive via EOR): usa líquido mensal, 13º, 1/3 de férias e FGTS
  pj          já recebe como PJ/PF no Brasil em BRL: líquido mensal informado
  contractor  recebe em moeda estrangeira morando no Brasil (PF ou PJ)
  local       empregado morando no exterior: compara a sobra mensal (líquido − custo de vida)
"""
from __future__ import annotations

import argparse
import json
import sys

DIAS_UTEIS_ANO = 260


def f(d: dict, k: str, default=0.0) -> float:
    v = d.get(k, default)
    return float(v) if v not in (None, "") else float(default)


def clt_anual(o: dict) -> dict:
    liq = f(o, "liquido_mensal_brl")
    bruto = f(o, "bruto_mensal_brl", liq)
    ben = f(o, "beneficios_mensais_brl") * 12
    # 12 salários + 13º + 1/3 de férias (aprox. no líquido) + FGTS 8% sobre 13,33 salários
    dinheiro = liq * 12 + liq + liq / 3
    fgts = 0.08 * bruto * (13 + 1 / 3)
    return {
        "liquido_anual_brl": dinheiro + fgts,
        "beneficios_anuais_brl": ben,
        "dias_folga_pagos": 30,
        "nota": "CLT: 13º + 1/3 férias + FGTS incluídos (aprox.)",
    }


def pj_anual(o: dict) -> dict:
    return {
        "liquido_anual_brl": f(o, "liquido_mensal_brl") * f(o, "meses_pagos", 12),
        "beneficios_anuais_brl": f(o, "beneficios_mensais_brl") * 12,
        "dias_folga_pagos": f(o, "dias_folga_pagos", 0),
        "nota": "PJ/PF em BRL",
    }


def fator_contractor(o: dict, cfg: dict) -> tuple[float, float]:
    """Retorna (fator multiplicador sobre a base em moeda → BRL líquido, fx)."""
    moeda = o.get("moeda", "USD").upper()
    fx = f(cfg.get("cambio_brl", {}), moeda, 0)
    if fx <= 0:
        sys.exit(f"Informe cambio_brl.{moeda} no JSON (BRL por 1 {moeda}).")
    k = (1 - f(cfg, "custo_cambio_pct", 1.0) / 100) * (1 - f(o, "taxa_plataforma_pct") / 100) * (1 - f(o, "imposto_pct") / 100)
    return fx * k, fx


def contractor_anual(o: dict, cfg: dict) -> dict:
    fator, fx = fator_contractor(o, cfg)
    base_anual = f(o, "base_anual") or f(o, "base_mensal") * f(o, "meses_pagos", 12)
    bonus = f(o, "bonus_anual")
    garantido = bool(o.get("bonus_garantido", False))
    custos = f(o, "custos_mensais_brl") * 12
    pagos = f(o, "dias_folga_pagos", 0)
    desejados = f(cfg, "dias_folga_desejados", 30)
    nao_pagos = max(0.0, desejados - pagos)
    perda_folga = base_anual * fator * (nao_pagos / DIAS_UTEIS_ANO)
    liquido = base_anual * fator - custos - perda_folga + (bonus * fator if garantido else 0)
    return {
        "bruto_anual_moeda": base_anual,
        "moeda": o.get("moeda", "USD").upper(),
        "liquido_anual_brl": liquido,
        "bonus_potencial_brl": 0 if garantido else bonus * fator,
        "beneficios_anuais_brl": f(o, "beneficios_anuais") * fx,
        "dias_folga_pagos": pagos,
        "perda_folga_brl": perda_folga,
        "nota": f"{int(nao_pagos)} dias de folga não pagos descontados" if nao_pagos else "folga paga cobre o desejado",
    }


def local_mensal(o: dict, cfg: dict) -> dict:
    moeda = o.get("moeda", "EUR").upper()
    fx = f(cfg.get("cambio_brl", {}), moeda, 0)
    liq = f(o, "liquido_mensal")
    custo = f(o, "custo_vida_mensal")
    sobra = liq - custo
    return {
        "moeda": moeda, "liquido_mensal_moeda": liq, "custo_vida_mensal_moeda": custo,
        "sobra_mensal_moeda": sobra, "sobra_mensal_brl": sobra * fx if fx else None,
        "nota": "Comparar por sobra mensal (poupança), não por salário convertido.",
    }


def piso_contractor(o: dict, cfg: dict, alvo_anual_brl: float) -> float:
    """Base mensal mínima (moeda da oferta) para igualar o líquido anual alvo."""
    fator, _ = fator_contractor(o, cfg)
    meses = f(o, "meses_pagos", 12)
    nao_pagos = max(0.0, f(cfg, "dias_folga_desejados", 30) - f(o, "dias_folga_pagos", 0))
    efetivo = meses * fator * (1 - nao_pagos / DIAS_UTEIS_ANO)
    return (alvo_anual_brl + f(o, "custos_mensais_brl") * 12) / efetivo if efetivo > 0 else float("nan")


def calcular(item: dict, cfg: dict) -> dict:
    tipo = item.get("tipo", "contractor").lower()
    if tipo == "clt":
        r = clt_anual(item)
    elif tipo == "pj":
        r = pj_anual(item)
    elif tipo == "contractor":
        r = contractor_anual(item, cfg)
    elif tipo == "local":
        r = local_mensal(item, cfg)
    else:
        sys.exit(f"tipo desconhecido: {tipo}")
    r["nome"], r["tipo"] = item.get("nome", tipo), tipo
    return r


def num(x) -> str:
    return f"{x:,.0f}".replace(",", ".")


def brl(x) -> str:
    if x is None:
        return "—"
    return "R$ " + num(x)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("arquivo")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with open(a.arquivo, encoding="utf8") as fh:
        cfg = json.load(fh)

    atual = calcular(cfg["atual"], cfg) if cfg.get("atual") else None
    ofertas = [calcular(o, cfg) for o in cfg.get("ofertas", [])]
    alvo = atual["liquido_anual_brl"] if atual and "liquido_anual_brl" in atual else None
    margem = f(cfg, "margem_risco_pct", 20) / 100
    for raw, r in zip(cfg.get("ofertas", []), ofertas):
        if r["tipo"] == "contractor" and alvo:
            r["piso_base_mensal_empate"] = piso_contractor(raw, cfg, alvo)
            r["piso_base_mensal_com_margem"] = piso_contractor(raw, cfg, alvo * (1 + margem))
        if alvo and "liquido_anual_brl" in r:
            r["vs_atual_pct"] = 100 * (r["liquido_anual_brl"] / alvo - 1)

    if a.json:
        print(json.dumps({"atual": atual, "ofertas": ofertas}, ensure_ascii=False, indent=2))
        return

    print("# Comparação de ofertas (estimativa)\n")
    fx = ", ".join(f"{k} {v}" for k, v in cfg.get("cambio_brl", {}).items())
    print(f"Câmbio usado (BRL): {fx} · custo de câmbio {f(cfg, 'custo_cambio_pct', 1.0)}% · "
          f"folga desejada {int(f(cfg, 'dias_folga_desejados', 30))} dias/ano\n")
    print("| | Tipo | Líquido anual (BRL) | Líquido mensal equiv. | Bônus não garantido | Benefícios/ano | Folga paga | vs atual |")
    print("|---|---|---|---|---|---|---|---|")
    linhas = ([atual] if atual else []) + ofertas
    for r in linhas:
        if r["tipo"] == "local":
            continue
        liq = r["liquido_anual_brl"]
        vs = r.get("vs_atual_pct")
        print(f"| {r['nome']} | {r['tipo']} | {brl(liq)} | {brl(liq / 12)} | {brl(r.get('bonus_potencial_brl')) if r.get('bonus_potencial_brl') else '—'} | "
              f"{brl(r.get('beneficios_anuais_brl'))} | {int(r.get('dias_folga_pagos', 0))} dias | {'—' if vs is None else f'{vs:+.0f}%'} |")
    for r in ofertas:
        if r["tipo"] == "local":
            print(f"\n**{r['nome']} (morando fora):** líquido {num(r['liquido_mensal_moeda'])} {r['moeda']} − custo de vida "
                  f"{num(r['custo_vida_mensal_moeda'])} = sobra **{num(r['sobra_mensal_moeda'])} {r['moeda']}/mês** "
                  f"(≈ {brl(r['sobra_mensal_brl'])}). {r['nota']}")
    for r in ofertas:
        if "piso_base_mensal_empate" in r:
            print(f"\n**Piso para {r['nome']}:** base de **{num(r['piso_base_mensal_empate'])} {r['moeda']}/mês** empata com o atual; "
                  f"com margem de risco de {int(margem * 100)}%: **{num(r['piso_base_mensal_com_margem'])} {r['moeda']}/mês**.")
    print("\n> Estimativa com os parâmetros informados (imposto, custos, câmbio). Valide imposto e estrutura com contador. "
          "Contractor não tem 13º, férias, FGTS nem estabilidade — a margem de risco existe por isso.")


if __name__ == "__main__":
    main()
