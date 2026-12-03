---
name: gringa-diagnostico
description: Onboarding e diagnóstico de carreira internacional para qualquer profissão. Entrevista a pessoa (área, senioridade, experiência, idiomas, objetivo, restrições, histórico de candidaturas), avalia viabilidade das rotas (remoto do Brasil, relocação com visto, freelance, cidadania europeia, estudo), escolhe país e trilha, mede prontidão em 8 dimensões e gera perfil.md e plano.md com metas semanais e KPIs. Use ao começar, quando a pessoa disser "quero trabalhar fora/na gringa", ou para refazer o plano ao mudar de objetivo.
---

# Diagnóstico e plano

> **Caminhos:** `knowledge/`, `templates/` e `scripts/` ficam na raiz do projeto primeira-vaga-gringa (o diretório atual
> se você roda dentro do clone; senão, dois níveis acima desta pasta). Dados da pessoa: `perfis/<slug>/`
> no diretório de trabalho atual. Princípios gerais: `gringa-mentor` / `AGENTS.md`.

## 1. Combine o formato (1 mensagem)

Explique que serão ~15 minutos de perguntas e que quanto mais detalhe, mais personalizado
fica o plano. Ofereça dois modos: **conversa** (uma pergunta por vez) ou **formulário**
(blocos de 3–5 perguntas). Se a pessoa colar currículo/LinkedIn, extraia o máximo dele e
pergunte só o que faltar.

Crie o slug (`nome-sobrenome`, minúsculo, sem acento) e a pasta a partir de
`templates/perfil.md`.

## 2. Entrevista

Blocos (pule o que já souber):

**A. Quem é e o que faz**
- Profissão/área, cargo atual, senioridade real (anos fazendo o trabalho, não só no cargo)
- Setor(es), tamanho das empresas, regime (CLT, PJ, autônomo, servidor)
- 3 a 5 resultados concretos com número (receita, economia, prazo, volume, usuários, pacientes, projetos)
- Ferramentas, métodos, certificações; formação (curso, instituição, ano)
- É profissão regulamentada no Brasil (conselho: CRM, COREN, CREA, CRC, OAB, CRP...)?

**B. Idiomas**
- Inglês e outros: autoavaliação CEFR (A1–C2) por habilidade (fala, escuta, leitura, escrita)
- Já usou no trabalho? Já fez entrevista no idioma? Tem certificado (e validade)?
- Se a pessoa topar, faça um mini-teste agora: 3 perguntas abertas em inglês
  (apresentação, um projeto, um conflito) e estime o nível com a rubrica de `gringa-idiomas`.

**C. Objetivo**
- O que é "trabalhar fora" para ela: morar fora? ganhar em moeda forte morando no Brasil? os dois em fases?
- Países desejados e por quê; países descartados
- Família/dependentes, cidadania europeia (ou processo em andamento), passaporte, outros vínculos
- Salário atual (bruto mensal) e o mínimo aceitável lá fora; moeda
- Prazo desejado e urgência (0–10) e o motivo

**D. Restrições e recursos**
- Horas por semana disponíveis para o plano (realista)
- Orçamento para provas de idioma, revalidação de diploma, viagem, visto
- Fuso/horário que consegue trabalhar
- Limitações (saúde, cuidado de alguém, emprego atual que exige sigilo da busca)

**E. Histórico**
- Já tentou? Quantas candidaturas, onde, quantas respostas, até que etapa chegou
- Recebe contato de recrutador hoje? Quantos por mês, de onde?
- Links: LinkedIn, portfólio, GitHub/Behance/site, currículo em inglês (cole o texto)

## 3. Escolha da trilha, rota e país

1. Mapeie a profissão para `knowledge/trilhas/<trilha>.md` (se misto, principal + secundária).
   Leia a seção **Viabilidade por rota** e **Credenciais**.
2. Leia `knowledge/rotas.md`. Para cada rota, dê nota de viabilidade **para esta pessoa**:

| Rota | Viabilidade (alta/média/baixa/inviável) | Pré-requisito que falta | Tempo estimado |
|---|---|---|---|

3. Para os 1–3 países candidatos, leia `knowledge/paises/<pais>.md` e compare: rota de
   entrada, idioma, reconhecimento de diploma, mercado da trilha, custo de entrada.
4. Recomende **uma rota principal e uma de contingência**, com o raciocínio em 3–5 linhas.
   Se o desejo da pessoa não for viável no prazo, diga isso claramente e proponha a
   sequência (ex.: "remoto do Brasil por 12–18 meses → relocação com histórico internacional").

## 4. Prontidão (0–3 em cada dimensão)

| Dimensão | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Posicionamento (LinkedIn/prova pública) | inexistente/em PT | em EN genérico | EN com palavras-chave | recebe contato recorrente |
| Currículo e cover letter | só PT | tradução literal | EN no padrão do país | versão por vaga com métricas |
| Idioma de trabalho | < B1 | B1 | B2 | C1+ |
| Comunicação/storytelling | trava ao se apresentar | apresenta sem estrutura | pitch e STAR ok | conduz a conversa |
| Etapa técnica/case da trilha | nunca fez | fez no BR | treinou no formato de fora | aprovado em processo de fora |
| Elegibilidade (visto/credencial/diploma) | bloqueio sem plano | bloqueio com plano | parcial | livre |
| Negociação e pacote | não conhece | conhece o básico | tem dados de mercado | já negociou em moeda forte |
| Estrutura legal/financeira (PJ, câmbio, impostos) | nada | sabe que precisa | plano com contador | pronta |

Some os pontos (máx. 24). Os **3 menores** viram os gargalos prioritários do plano.
Mostre a tabela preenchida com uma linha de justificativa por nota.

## 5. Plano

Gere `plano.md` a partir de `templates/plano.md`:
- Rota principal e contingência, país(es), trilha, cargo-alvo em inglês (2–3 títulos)
- Faixa salarial-alvo com fonte (ou `[verificar]` + onde pesquisar)
- Fases com entregáveis concretos e semana estimada, respeitando as horas disponíveis
- Metas semanais (ex.: N candidaturas **direcionadas**, M conversas de networking, X horas de idioma, 1 mock)
- KPIs por fase (ex.: contatos de recrutador/semana, taxa de resposta, avanço screen→técnica)
- Riscos e o plano B de cada um
- Próximas 3 ações (para esta semana)

Calibre metas pela trilha e pela rota: perfis de tecnologia remota costumam receber contato
passivo depois de um bom posicionamento; áreas reguladas dependem primeiro da credencial;
freelance depende de prova e de prospecção ativa. Não copie meta de uma trilha para outra.

## 6. Feche

- Mostre o resumo (perfil em 5 linhas, notas de prontidão, rota, 3 ações) e peça ajuste.
- Grave `perfil.md`, `plano.md`, crie `tracker.csv` (cabeçalho de `templates/tracker.csv`) e
  a primeira entrada de `diario.md`.
- Indique a próxima skill (normalmente `gringa-linkedin` ou, em trilha regulada, o passo de credencial).
