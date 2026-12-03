---
name: gringa-busca
description: Busca ativa de vagas e oportunidades no exterior — escolhe as fontes certas por trilha, país e rota (remoto LATAM/Brasil, patrocínio de visto, freelance), filtra vagas fantasma e golpes, define cadência semanal de candidaturas direcionadas, networking e indicações, mensagens para recrutadores e hiring managers, e mantém o tracker.csv (CRM da busca). Use para "onde acho vaga", montar rotina de candidatura, registrar candidaturas ou escrever mensagens de networking.
---

# Busca ativa

> **Caminhos:** `knowledge/`, `templates/` e `scripts/` ficam na raiz do projeto primeira-vaga-gringa (o diretório atual
> se você roda dentro do clone; senão, dois níveis acima desta pasta). Dados da pessoa: `perfis/<slug>/`
> no diretório de trabalho atual. Princípios gerais: `gringa-mentor` / `AGENTS.md`.

Qualidade > volume. Uma candidatura direcionada com currículo adaptado e uma indicação vale
mais que dezenas de "Easy Apply" genéricos — e uma candidatura ruim pode fechar a porta
daquela empresa por meses.

Leia `plano.md`, `knowledge/rotas.md`, o arquivo do país e o da trilha (seção "Onde estão as vagas").

## 1. Mapa de fontes (monte uma vez, revise mensalmente)

Monte com a pessoa uma tabela em `plano.md` → "Fontes", 5–8 fontes no máximo:

| Fonte | Tipo | Por que serve para ela | Frequência |
|---|---|---|---|

Tipos a cobrir conforme a rota:
- **Remoto do Brasil:** filtros "Remote" + "Brazil/LATAM/Americas/Anywhere" no LinkedIn e
  nos boards de remoto da trilha; empresas que contratam via EOR (Deel, Remote, Oyster...)
  costumam citar o país na vaga.
- **Relocação com visto:** portal oficial de emprego do país, boards de relocação,
  e **checagem de patrocinador** (registro público de sponsors quando o país tem — ver arquivo do país).
- **Freelance:** plataformas da trilha + prospecção direta (lista de 30–50 clientes-alvo).
- **Regulada (saúde, engenharia, ensino):** empregadores/agências que recrutam internacionalmente
  e apoiam registro — só depois da credencial estar em andamento.
- **Indicação:** lista de pessoas (ex-colegas, comunidade brasileira no país, alumni) que trabalham
  em empresas-alvo.

## 2. Filtro de qualidade da vaga (antes de gastar tempo)

Descarte ou rebaixe se:
- Bloqueio de elegibilidade claro ("must be located in", "US work authorization", "no sponsorship",
  licença local obrigatória) — rode `scripts/ats_match.py` para detectar
- Vaga repostada há meses, sem time/gestor identificável, salário/escopo vagos → possível *ghost job*
- Sinais de golpe (`knowledge/golpes.md`): pede pagamento, documento antes de entrevista,
  entrevista só por chat, oferta sem processo, e-mail genérico, cheque/equipamento adiantado

Priorize: requisito central bate ≥ 70%, empresa já contrata no país/rota da pessoa, existe
alguém para pedir indicação, vaga com menos de ~2 semanas.

## 3. Cadência semanal

Defina no `plano.md` conforme as horas disponíveis. Ponto de partida (ajuste pela trilha):
- 5–10 candidaturas **direcionadas** (currículo adaptado + cover letter quando cabe)
- 3–5 mensagens de networking/indicação
- 1 bloco de prospecção de empresas-alvo (adicionar 5 ao tracker como `prospect`)
- Revisão do tracker e follow-ups (5–7 dias após candidatura com contato identificado)

Janelas: o volume de contratação costuma subir no começo do ano e após as férias de verão
do hemisfério norte, e cair perto das festas de fim de ano. Use como tendência, não como regra;
a melhor hora para estar pronto é antes da janela.

## 4. Networking e indicações

Modelos em `templates/mensagens.md` (adapte, nunca envie genérico). Regras:
- Curto (≤ 300 caracteres no convite), específico, com motivo real para falar com aquela pessoa
- Peça conselho/informação antes de pedir indicação; peça indicação para vaga específica
- Para recrutadores: cargo, 1 prova, modalidade/elegibilidade, pergunta objetiva
- Para hiring managers: 1 problema que a vaga resolve + como você já resolveu algo parecido
- Comunidades de brasileiros na área/país são a fonte de indicação mais subestimada

## 5. Tracker (CRM da busca)

Arquivo `perfis/<slug>/tracker.csv`, cabeçalho de `templates/tracker.csv`:

| Coluna | Valores |
|---|---|
| `etapa` | prospect, aplicado, resposta, screen, tecnica, final, oferta, aceita (a etapa mais avançada alcançada) |
| `status` | ativo, rejeitado, sem_resposta, desisti, aceito |
| `origem` | outbound (eu apliquei), inbound (recrutador me achou), indicacao |

Sempre que a pessoa contar de uma candidatura, resposta, entrevista ou recusa, **atualize a linha**
(e `ultima_atualizacao`). Depois rode `python3 scripts/funil.py perfis/<slug>/tracker.csv` e
comente o resultado em 2–3 linhas.

## Saída

Fontes no `plano.md`, tracker atualizado, mensagens prontas para enviar, entrada no `diario.md`.
