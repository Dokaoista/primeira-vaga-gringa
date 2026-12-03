---
name: gringa-curriculo
description: Currículo e cover letter para vagas no exterior — monta o currículo mestre (inventário de conquistas), gera a versão no padrão de cada país (resume EUA, CV UK/Irlanda, Lebenslauf, Europass, Canadá, Austrália), adapta para cada vaga com checagem de palavras-chave e bloqueios de elegibilidade (scripts/ats_match.py) e escreve a cover letter. Use para criar, traduzir, revisar ou adaptar currículo/CV/resume ou carta de apresentação.
---

# Currículo e cover letter

> **Caminhos:** `knowledge/`, `templates/` e `scripts/` ficam na raiz do projeto primeira-vaga-gringa (o diretório atual
> se você roda dentro do clone; senão, dois níveis acima desta pasta). Dados da pessoa: `perfis/<slug>/`
> no diretório de trabalho atual. Princípios gerais: `gringa-mentor` / `AGENTS.md`.

Nunca traduza o currículo brasileiro linha a linha. Fluxo: **mestre → base do país → versão da vaga**.
Leia `knowledge/paises/<pais>.md` (seção Currículo e Cover letter) e `knowledge/trilhas/<trilha>.md`.

## 1. Currículo mestre (uma vez)

`perfis/<slug>/curriculos/mestre.md` a partir de `templates/curriculo-mestre.md`.
É o inventário completo, sem limite de páginas, em inglês. Para cada experiência, extraia
com perguntas:
- Contexto: empresa (o que faz, tamanho, mercado), time, a quem reportava
- 6–10 conquistas no formato **verbo forte + o quê + resultado medido + como**
  ("Cut month-end close from 10 to 6 days by automating bank reconciliations in Power Query")
- Perguntas para achar número: quanto/quantos? em quanto tempo? comparado a quê? para quantas pessoas/clientes/pacientes? qual o risco evitado?
- Sem número exato? Use ordem de grandeza honesta ("~30%", "dozens of", "200+") e marque
  com a pessoa que ela consegue sustentar isso numa entrevista.

Regra: **nada inventado**. Se não aconteceu, não entra.

## 2. Base por país

`curriculos/<pais>-base.md`. Aplique as normas do arquivo do país. Padrões comuns:
- Tamanho: 1 página até ~5–7 anos de experiência; 2 páginas depois (exceções: academia → CV longo; Alemanha e Europass seguem formato próprio)
- Sem foto, idade, estado civil, CPF, endereço completo (exceto onde o país espera — ver arquivo)
- Cabeçalho: nome, cargo-alvo, cidade + país, e-mail, telefone com +55, LinkedIn, portfólio; status de trabalho quando relevante ("Open to remote · Brazil-based contractor", "Stamp 4 holder", "EU citizen")
- Seções: Summary (2–3 linhas) → Experience → Skills → Education → Certifications → Languages
- Títulos e diplomas com equivalência de mercado; não use siglas brasileiras sem explicar (CLT, PJ, ENEM, TCC — remova)
- Formato ATS: uma coluna, sem tabela/ícone/barra de nível de habilidade, fontes padrão, datas `Mon YYYY`
- Inglês do país (US vs UK spelling: *optimize/optimise*, *resume/CV*)

## 3. Versão por vaga (a cada candidatura relevante)

1. Salve a vaga em `curriculos/vagas/<empresa>-<cargo>.txt`.
2. Rode `python3 scripts/ats_match.py curriculos/<pais>-base.md curriculos/vagas/<arquivo>.txt`.
3. **Leia primeiro os bloqueios de elegibilidade** (local, autorização de trabalho, "no
   sponsorship", idioma, licença, anos mínimos). Se houver bloqueio real, diga e sugira não
   aplicar ou aplicar sabendo do risco.
4. Ajuste: summary com o título da vaga, reordene bullets pelo que a vaga pede, inclua
   palavras-chave que a pessoa **realmente** tem (com a grafia da vaga), corte o irrelevante.
   Meta: cobertura alta do núcleo sem enfiar termo que ela não domina.
5. Salve como `curriculos/<pais>-<empresa>.md`. Se o ambiente tiver `pandoc`, ofereça exportar
   (`pandoc arquivo.md -o arquivo.docx`); PDF simples e DOCX são os formatos mais seguros.

## 4. Cover letter

Quando: obrigatória se a vaga pede; esperada em vários países (ver arquivo do país);
recomendada quando há algo a explicar (mudança de área, relocação, remoto do Brasil).
Até ~300 palavras, `cartas/<empresa>.md`:

1. **Gancho**: cargo + por que esta empresa (algo específico: produto, notícia, missão) + resultado-chave seu.
2. **Prova**: 2–3 conquistas mapeadas para os 2–3 requisitos principais da vaga.
3. **Encaixe**: como trabalha (fuso, idioma, autonomia, experiência com times internacionais) e,
   se for o caso, situação de visto/relocação dita de forma objetiva e positiva.
4. **Fechamento**: chamada para conversa.

Sem repetir o currículo, sem clichê, sem "To whom it may concern" quando dá para achar o nome.

## 5. Revisão final (checklist)

- [ ] Bloqueios de elegibilidade checados
- [ ] Cada bullet tem resultado ou escopo; nenhum começa com "Responsible for"
- [ ] Nenhuma informação que a pessoa não sustenta em entrevista
- [ ] Ortografia do inglês do país; datas e títulos consistentes com o LinkedIn
- [ ] Arquivo nomeado `Nome-Sobrenome-Cargo.pdf`
- [ ] Linha adicionada ao `tracker.csv` quando a candidatura for enviada
