---
description: Analisa uma vaga — elegibilidade, aderência, currículo adaptado, cover letter e registro no tracker
argument-hint: "<link ou texto da vaga>"
---
Analise esta vaga para o perfil ativo em perfis/:
1. Salve a descrição em perfis/<slug>/curriculos/vagas/<empresa>-<cargo>.txt.
2. Rode scripts/ats_match.py com o currículo base do país e mostre primeiro os bloqueios de elegibilidade.
3. Dê um veredito: aplicar / aplicar com ressalva / não aplicar — com o porquê em 3 linhas.
4. Se for aplicar: gere o currículo adaptado e a cover letter (skill gringa-curriculo), sugira 1–2 pessoas
   para pedir indicação e a mensagem (skill gringa-busca), e adicione a linha no tracker.csv.
Vaga: $ARGUMENTS
