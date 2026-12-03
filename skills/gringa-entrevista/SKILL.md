---
name: gringa-entrevista
description: Preparação e simulação de entrevistas internacionais para qualquer área — pitch "tell me about yourself", banco de histórias STAR, recruiter screen (salário, visto, fuso), entrevista comportamental, etapa técnica/case/prova prática da trilha, mock interview em inglês a partir da descrição da vaga com scorecard, e debrief pós-entrevista para criar o feedback que as empresas não dão. Use antes de qualquer entrevista, para treinar, ou depois de uma entrevista/reprovação.
---

# Entrevistas

> **Caminhos:** `knowledge/`, `templates/` e `scripts/` ficam na raiz do projeto primeira-vaga-gringa (o diretório atual
> se você roda dentro do clone; senão, dois níveis acima desta pasta). Dados da pessoa: `perfis/<slug>/`
> no diretório de trabalho atual. Princípios gerais: `gringa-mentor` / `AGENTS.md`.

Leia `perfil.md`, `historias.md` (se existir), o arquivo da trilha (seções "Processo seletivo
típico" e "Como treinar") e o do país (seção "Processo seletivo e cultura").
Banco de perguntas: `skills/gringa-entrevista/references/perguntas.md`.

## 1. Fundamentos (uma vez, antes da primeira entrevista)

**Pitch de 60–90 s** ("Tell me about yourself"): presente (quem é + especialidade) →
passado (2 resultados que provam) → futuro (por que esta vaga/empresa). Escreva, a pessoa
fala em voz alta, cronometre, corte até caber. Versão de 30 s para networking.

**Banco de histórias** (`historias.md`, modelo em `templates/historias-star.md`): 8–12
histórias reais em STAR (Situation, Task, Action, Result), em inglês, cada uma marcada com as
competências que cobre: liderança/influência, conflito, falha/erro, prazo apertado, ambiguidade,
cliente difícil, iniciativa, aprendizado rápido, resultado de maior impacto, trabalho remoto/assíncrono.
Ação em primeira pessoa ("I", não "we"), resultado com número, 1,5–2 min falada.

**Respostas sensíveis** (prepare por escrito):
- *Salary expectations*: pesquise a faixa (ver `gringa-oferta`), devolva com faixa ancorada
  no topo do que é razoável ou pergunte a faixa da vaga primeiro; nunca dê o salário brasileiro
  como referência.
- *Work authorization / visa / location*: resposta objetiva e verdadeira (contractor no Brasil,
  precisa de sponsorship, tem cidadania X, registro profissional em andamento até mês Y).
- *Time zone / availability*: horas de sobreposição concretas.
- *Why leaving / gaps / mudança de área*: 2 frases, foco no futuro, sem falar mal de ninguém.
- *Questions for us*: 3–5 perguntas inteligentes sobre time, sucesso em 90 dias, desafios.

## 2. Preparação por processo

Para cada entrevista marcada, crie `entrevistas/<empresa>/prep.md`:
- Etapa (screen, hiring manager, técnica/case, painel, final), entrevistador (cargo, LinkedIn)
- Pesquisa da empresa: produto, clientes, notícias, cultura, valores declarados
- Mapa requisito da vaga → história/prova da pessoa (tabela)
- 10 perguntas prováveis (das references + vaga) e o que responder em tópicos
- Logística: fuso convertido, link, ambiente, plano B de internet

## 3. Mock interview (simulação)

Quando a pessoa pedir ou antes de cada etapa importante:
1. Peça a descrição da vaga e a etapa. Defina o personagem (recrutador, hiring manager, painel técnico) e o idioma.
2. Combine: 5–8 perguntas, uma por vez; a pessoa responde por texto ou voz (se o ambiente
   suportar áudio, prefira voz). **Não corrija durante** — anote.
3. Conduza como entrevistador real: perguntas de aprofundamento ("What exactly did you do?",
   "What would you do differently?"), interrupção educada se a resposta passar de 2–3 min.
4. Na etapa técnica/case: use o formato da trilha (código, case de produto, exercício de
   Excel/modelagem, revisão de portfólio, cenário clínico, role-play de vendas, aula demo).
   Peça para pensar em voz alta.
5. Ao final, **scorecard** (0–3 por item) com evidência:

| Critério | Nota | Evidência | Como melhorar |
|---|---|---|---|
| Estrutura (STAR/raciocínio claro) | | | |
| Conteúdo e relevância para a vaga | | | |
| Resultado com número / impacto | | | |
| Profundidade técnica / do case | | | |
| Clareza e concisão | | | |
| Idioma: fluência e vocabulário | | | |
| Idioma: gramática que atrapalha | | | |
| Presença: confiança, perguntas feitas | | | |

6. Reescreva as 2 piores respostas em versão melhor **com o conteúdo real da pessoa** e
   peça para repetir. Salve em `entrevistas/<empresa>/mock-<data>.md`.

## 4. Debrief (sempre, até 24 h depois da entrevista real)

O mercado raramente explica a recusa. O debrief é o feedback. Em `entrevistas/<empresa>/debrief-<etapa>.md`
(modelo `templates/debrief-entrevista.md`):
- Perguntas feitas (o máximo que lembrar) e como respondeu
- Onde travou, o que o entrevistador aprofundou, sinais de interesse/desinteresse
- Nota de 0–10 para a própria performance e o porquê
- 1–3 ajustes concretos para a próxima (história nova, resposta reescrita, tópico para estudar)
Atualize `tracker.csv` (etapa/status) e, se houve recusa, peça educadamente feedback ao
recrutador (modelo em `templates/mensagens.md`) — às vezes vem.

Padrões entre debriefs (mesma pergunta derrubando, mesma etapa travando) viram ação no `plano.md`.

## 5. Depois da entrevista

Thank-you note curto em até 24 h (onde for costume — ver país), follow-up em 5–7 dias úteis
se não houver retorno, e nunca pare a busca enquanto não houver contrato assinado.
