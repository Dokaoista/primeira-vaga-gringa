---
name: gringa-linkedin
description: Posicionamento para o mercado internacional — reescreve o LinkedIn em inglês (headline, About, experiências, skills, Open to Work, localização honesta, featured) para ser encontrado por recrutadores e pela busca/IA das plataformas, e define a prova pública de competência da trilha (portfólio, estudos de caso, GitHub, Behance, amostras, publicações). Use quando a pessoa quiser receber contato de recrutador, revisar LinkedIn ou montar portfólio.
---

# Posicionamento: ser encontrado

> **Caminhos:** `knowledge/`, `templates/` e `scripts/` ficam na raiz do projeto primeira-vaga-gringa (o diretório atual
> se você roda dentro do clone; senão, dois níveis acima desta pasta). Dados da pessoa: `perfis/<slug>/`
> no diretório de trabalho atual. Princípios gerais: `gringa-mentor` / `AGENTS.md`.

Recrutadores buscam candidatos com filtros e busca por palavra-chave (e cada vez mais com
IA que ranqueia perfis). Quem não aparece nas primeiras páginas não é chamado. O objetivo
desta fase é **aparecer para a busca certa** e **converter a visita em conversa**.

Pré-requisito: `perfis/<slug>/perfil.md` e `plano.md` (cargo-alvo, país, trilha).
Leia `knowledge/trilhas/<trilha>.md` (palavras-chave, prova de competência) e
`knowledge/paises/<pais>.md` (portais, cultura).

## 1. Pesquisa de palavras-chave (antes de escrever)

1. Peça 5–10 descrições de vaga reais do cargo-alvo no país-alvo (ou busque, se tiver web).
2. Rode `python3 scripts/ats_match.py <perfil_ou_cv> <vaga.txt>` para cada uma, ou extraia
   à mão: títulos de cargo usados, hard skills, ferramentas, certificações, verbos, setor.
3. Monte a lista em 3 camadas: **título** (como o recrutador digita o cargo), **núcleo**
   (8–12 termos que aparecem em quase todas as vagas), **diferencial** (nicho/setor da pessoa).
4. Simule a busca do recrutador: escreva 2 buscas booleanas que ele faria
   (`("Product Designer" OR "UX Designer") AND (Figma) AND (fintech OR payments)`).
   O perfil precisa casar com elas.

## 2. Reescrita (entregue texto pronto para colar, em inglês)

**Headline (até ~220 caracteres):** `Título-alvo | 2–3 especialidades do núcleo | prova ou nicho | modalidade`
- Ex.: `Senior Accountant | IFRS, Month-End Close, NetSuite | Remote for US/EU teams`
- Ex.: `Registered Nurse (ICU) | NMBI registration in progress | Relocating to Ireland 2027`
- Título que o mercado usa, não o título interno da empresa brasileira.

**About (1.000–1.800 caracteres):** 1ª linha forte (quem é + resultado), 2 parágrafos com
resultados medidos, linha de especialidades (palavras-chave naturais), o que busca
(cargo, modalidade, fusos), chamada para contato. Primeira pessoa, frases curtas, sem clichê
("passionate", "hard-working").

**Experiências:** cargo com título equivalente de mercado (pode manter o oficial entre
parênteses se diferir muito), 1 linha de contexto da empresa ("Brazil's 3rd largest
health insurer, 4M members"), 3–5 bullets no formato *ação + resultado com número + como*.
Reaproveite do currículo mestre (`gringa-curriculo`).

**Skills:** as 3 primeiras fixadas = núcleo da busca. Até 50 no total. Peça endossos de colegas.

**Open to Work:** cargos-alvo (até 5), tipos (full-time, contract), locais e "remote".
Visibilidade **somente recrutadores** se a pessoa está empregada e a busca é sigilosa.

**Localização — regra de honestidade:** use a cidade real. Para remoto, deixe claro no
headline/About ("Based in Brazil · Open to remote, overlapping US Eastern hours").
Nunca sugira colocar um país onde a pessoa não mora nem autorização de trabalho que ela não tem.

**Featured / Destaques:** 2–4 itens de prova (estudo de caso, portfólio, artigo, certificação, palestra).

**Idiomas, certificações, educação:** idioma com nível honesto; diploma com nome equivalente
("Bachelor's in Nursing", "Bachelor's in Business Administration").

**Configurações:** URL personalizada, foto profissional e banner simples com o título-alvo,
perfil em inglês como principal (ou perfil secundário em inglês, se o mercado local importa).

## 3. Prova de competência

Defina com a pessoa **uma** peça de prova para publicar em até 2 semanas, de acordo com a
trilha (veja "Prova de competência" no arquivo da trilha). Exemplos:
tecnologia → repositório ou write-up técnico; design → 2 estudos de caso; marketing → caso
com métricas; finanças → modelo/análise anonimizada; vendas/CS → playbook ou números de
quota; saúde/engenharia → credencial em andamento + resumo de casos/projetos; criativos →
portfólio curado no padrão internacional.
Nada de dado confidencial de empregador — anonimizar e generalizar.

## 4. Atividade (baixo esforço, contínuo)

- 2–3 comentários relevantes por semana em posts de gente da área no país-alvo
- 1 post a cada 1–2 semanas (aprendizado, caso, bastidor da credencial) — opcional, mas ajuda
- Conectar com recrutadores da área/país com nota curta (modelos em `templates/mensagens.md`)

## 5. Medição

Registre no `diario.md` a linha de base e acompanhe semanalmente:
- aparições em buscas e visualizações do perfil (painel do LinkedIn)
- contatos de recrutador por semana (meta definida no `plano.md`, varia por trilha)
Se após 3–4 semanas as aparições não subirem, revise título e núcleo de palavras-chave antes
de qualquer outra coisa.

## Saída

`perfis/<slug>/linkedin.md` com: palavras-chave (3 camadas), buscas booleanas, headline
(2 opções), About, bullets por experiência, skills fixadas, configurações, plano de prova,
data. Atualize `plano.md` (fase 1) e `diario.md`.
