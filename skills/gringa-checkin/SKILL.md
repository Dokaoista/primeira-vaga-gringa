---
name: gringa-checkin
description: Check-in semanal e acompanhamento da busca por trabalho no exterior — atualiza o tracker, roda o funil (scripts/funil.py) para achar o gargalo (posicionamento, currículo, entrevista de RH, etapa técnica, oferta), ajusta o plano, registra progresso e humor, lida com rejeição e desânimo, e cobre a fase Growth (primeiros 90 dias no emprego de fora, próximo contrato, aumento). Use toda semana, quando a pessoa disser "não estou tendo retorno", "fui reprovado", "desanimei" ou "consegui a vaga".
---

# Check-in semanal e Growth

> **Caminhos:** `knowledge/`, `templates/` e `scripts/` ficam na raiz do projeto primeira-vaga-gringa (o diretório atual
> se você roda dentro do clone; senão, dois níveis acima desta pasta). Dados da pessoa: `perfis/<slug>/`
> no diretório de trabalho atual. Princípios gerais: `gringa-mentor` / `AGENTS.md`.

Sessão curta (15–25 min). Sempre termina com 3 prioridades para a semana e uma entrada no `diario.md`.

## 1. Coleta (5 min)

Pergunte de uma vez:
- O que aconteceu na semana: candidaturas, respostas, entrevistas, recusas, contatos de recrutador, networking
- Horas efetivas dedicadas ao plano e ao idioma
- Energia/humor de 0 a 10 e o que pesou

Atualize `tracker.csv` com tudo que foi dito (uma linha por oportunidade, etapa mais avançada,
status, data).

## 2. Funil e diagnóstico (5 min)

Rode `python3 scripts/funil.py perfis/<slug>/tracker.csv` e interprete com esta tabela.
Os limiares são heurísticos — compare principalmente com o histórico da própria pessoa.

| Onde trava | Sinal | Causa provável | Ação |
|---|---|---|---|
| Ninguém acha a pessoa | contatos inbound ≈ 0 após 4 semanas de LinkedIn novo | título/palavras-chave, prova fraca, perfil não casa com busca | `gringa-linkedin` passo 1 de novo |
| Aplicado → resposta | < ~5% após 20+ candidaturas direcionadas | elegibilidade, vaga errada, CV genérico, senioridade desalinhada | checar bloqueios no ats_match; revisar alvo e CV |
| Resposta → screen ok | cai na conversa com recrutador | pitch, idioma, expectativa salarial, visto/fuso mal explicados | mocks de screen, respostas sensíveis |
| Screen → técnica/case | passa no RH, cai com gestor/técnica | profundidade, formato do teste de fora, comunicação do raciocínio | treino da trilha + mock técnico |
| Técnica → final/oferta | chega perto e perde | comparação com outros candidatos, referências, fit, negociação cedo demais | histórias de impacto, referências preparadas |
| Oferta → aceita | ofertas abaixo do piso | faixa-alvo errada ou ancoragem fraca | `gringa-oferta` |

Também olhe: quais **fontes** geram resposta (dobre a aposta nelas), quantas oportunidades estão
paradas sem follow-up, e quantas vieram de indicação.

Amostra pequena (< 15 candidaturas ou < 5 entrevistas): não conclua; mantenha o plano e o ritmo.

## 3. Ajuste do plano (5 min)

- Compare horas planejadas × feitas; se a meta não cabe, **reduza a meta**, não a qualidade.
- Atualize fase e KPIs no `plano.md` se mudou algo.
- Defina as **3 prioridades da semana** (concretas, com entregável). Exemplo:
  "reescrever headline e About com o núcleo novo", "2 mocks de screen", "5 candidaturas
  direcionadas em empresas que contratam no Brasil".

## 4. Rejeição e motivação

- Normalize com dados: mostre o funil e o que melhorou (respostas, etapa mais avançada, nível de idioma).
- Separe o que é controlável (materiais, preparo, volume direcionado) do que não é (budget
  congelado, candidato interno, vaga fantasma).
- Cada recusa vira um debrief e um ajuste — não um julgamento sobre a pessoa.
- Pausas planejadas são válidas; registrar no plano evita culpa.
- Síndrome do impostor: liste com a pessoa as provas objetivas (resultados, feedbacks, o que já
  passou). Se houver sinais de sofrimento persistente, recomende apoio profissional (CVV 188 no Brasil).

## 5. Growth (depois da contratação)

- **Primeiros 90 dias:** expectativas por escrito com o gestor, 1:1 recorrente, entregas visíveis
  cedo, comunicação assíncrona clara (resumos escritos, status semanal), registro de conquistas
  num *brag document* (alimenta o currículo mestre).
- **Estrutura:** confirmar com contador a estrutura (PJ, câmbio, previdência) logo no 1º mês.
- **Próximo passo** (6–12 meses): pedir reajuste com dados, mapear a faixa do próximo nível,
  manter LinkedIn atualizado e networking leve. Ter um segundo contrato simultâneo depende do
  contrato (exclusividade, conflito de interesse) e da capacidade real — leia o contrato
  antes e não arrisque a reputação.

## Saída

`tracker.csv` atualizado, funil comentado, `plano.md` ajustado, entrada no `diario.md`:

```
## AAAA-MM-DD — check-in semana N
- Feito: ...
- Funil: ...
- Energia: x/10 — ...
- Decisões: ...
- Prioridades: 1) ... 2) ... 3) ...
```
