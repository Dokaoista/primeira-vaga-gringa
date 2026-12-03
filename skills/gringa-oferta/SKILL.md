---
name: gringa-oferta
description: Oferta, negociação e contrato no exterior — pesquisa de faixa salarial, cálculo do piso (walk-away) e comparação de ofertas em remuneração total e líquido mensal estimado em BRL (scripts/oferta.py), roteiro de contraproposta em inglês, alavancas do pacote (PTO pago, bônus, equipamento, saúde, educação, relocation), revisão de contrato cláusula a cláusula com red flags, e mapa da estrutura no Brasil (contractor PF/PJ, EOR, Simples/Fator R, câmbio, saída definitiva) com indicação de contador/advogado. Use quando surgir proposta, pergunta de pretensão salarial, contrato para assinar ou dúvida de PJ/impostos/câmbio.
---

# Oferta, negociação e contrato

> **Caminhos:** `knowledge/`, `templates/` e `scripts/` ficam na raiz do projeto primeira-vaga-gringa (o diretório atual
> se você roda dentro do clone; senão, dois níveis acima desta pasta). Dados da pessoa: `perfis/<slug>/`
> no diretório de trabalho atual. Princípios gerais: `gringa-mentor` / `AGENTS.md`.

Leia `knowledge/negociacao.md`, `knowledge/brasil-pj-impostos.md`, o arquivo do país
(seção "Salário e pacote") e o da trilha (seção "Pacote e negociação").
**Aviso obrigatório ao tocar em imposto, visto ou contrato:** é um mapa para a pessoa
chegar preparada ao contador/advogado, não um parecer.

## 1. Antes da oferta: números da pessoa

1. **Faixa de mercado** para cargo + senioridade + país/rota: 2–3 fontes (ver país/trilha:
   guias salariais, Levels.fyi, Glassdoor, faixas publicadas em vagas, comunidades).
   Remoto a partir do Brasil costuma pagar abaixo do salário local do país da empresa e
   acima do mercado brasileiro — a faixa certa é a de vagas "remote LATAM/Brazil" da trilha.
2. **Piso (walk-away)**: rode `scripts/oferta.py` com o emprego atual (veja o formato em
   `templates/ofertas.json`) — ele calcula quanto a oferta precisa pagar para empatar com o
   pacote atual depois de impostos, custos e câmbio. Some uma margem pelo risco (contractor
   sem estabilidade, sem 13º/férias/FGTS).
3. **Alvo e âncora**: alvo = topo realista da faixa; âncora = um pouco acima do alvo.
   Guarde em `ofertas/numeros.md`.

## 2. Quando a oferta chegar

1. Agradeça, demonstre interesse, **não aceite na hora**; peça a oferta por escrito e prazo
   (2–5 dias úteis é razoável).
2. Registre em `ofertas/<empresa>.json` e rode
   `python3 scripts/oferta.py perfis/<slug>/ofertas/<arquivo>.json` (várias ofertas no mesmo
   arquivo para comparar). Mostre a tabela e explique em 3–5 linhas.
3. Esclareça o que faltar: moeda, bruto/líquido, mensal/anual, tipo de contrato (empregado
   local, EOR, contractor), quem paga taxas da plataforma, dias pagos de folga, feriados,
   bônus (garantido?), equipamento, aviso prévio, data de início, período de experiência.

## 3. Negociação

- Negocie o **pacote**, não só a base: veja as alavancas em `knowledge/negociacao.md`.
- Uma contraproposta bem fundamentada raramente custa a oferta. Use dados (faixa, outra
  oferta real, escopo maior que o descrito), tom colaborativo, um número específico.
- Escreva o roteiro em inglês (e-mail e/ou fala) com: entusiasmo → número/alavancas →
  justificativa curta → abertura para conversar. Treine a fala com `gringa-entrevista`.
- Nunca invente oferta concorrente. Se a pessoa tem outro processo avançado, pode dizer isso.
- Saiba de antemão: o que aceita, o que troca por o quê, e o piso.

## 4. Contrato: revisão cláusula a cláusula

Peça o contrato e gere `ofertas/<empresa>-contrato.md` com a tabela:

| Cláusula | O que diz (resumo) | Risco | Pergunta/ajuste sugerido |
|---|---|---|---|

Checklist mínimo: partes e tipo de vínculo; remuneração, moeda, periodicidade, prazo de
pagamento e quem arca com taxas/câmbio; reajuste; folgas e feriados pagos; benefícios;
equipamento (propriedade, devolução); jornada e fuso; **exclusividade** e trabalhos paralelos;
**propriedade intelectual** (abrangência — só o que for feito para a empresa?); **não concorrência**
e não aliciamento (prazo, território); confidencialidade; rescisão (aviso, multa, justa causa);
período de experiência; lei aplicável e foro; seguro/responsabilidade (contractor); dados pessoais.

Red flags: pagamento só após 60–90 dias, IP sobre tudo que a pessoa criar inclusive fora do
trabalho, não concorrência ampla e longa, rescisão sem aviso de um lado só, contractor com
controle típico de empregado sem nenhuma contrapartida, valores diferentes do combinado.
Sugira advogado quando houver valor alto, relocação, não concorrência ou IP amplos.

## 5. Estrutura no Brasil (contractor) ou relocação

- **Contractor morando no Brasil:** apresente as opções de `knowledge/brasil-pj-impostos.md`
  (PF com carnê-leão × PJ no Simples × outros regimes; EOR que contrata como CLT no Brasil),
  com as perguntas para levar ao contador. Não recomende "LLC no exterior para pagar menos
  imposto" — é complexo e as regras brasileiras sobre entidades no exterior mudaram (ver arquivo).
- **Relocação:** pacote de mudança (passagens, moradia temporária, visto, mudança, família),
  residência fiscal, saída definitiva do Brasil, previdência e acordos (ver arquivo).

## 6. Depois de assinar

Atualize `tracker.csv` (etapa `aceita`, status `aceito`), avise as outras empresas em
processo com educação, registre no `diario.md` e passe para a fase Growth (`gringa-checkin`).
