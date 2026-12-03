---
trilha: Dados
inclui: [analista de dados, analista de BI, cientista de dados, engenheiro de dados, analytics engineer, engenheiro de ML / IA]
atualizado_em: 2026-12
verificado_em: 2026-12-03
---

# Trilha: dados

> Referência para o agente adaptar o plano. Confirme regras de credencial no órgão oficial.
> Para dev, DevOps, cloud e segurança, ver `tecnologia.md`.

## Cargos e títulos em inglês
| No Brasil | Em inglês (júnior → sênior) | Observação |
|---|---|---|
| Analista de dados | Data Analyst, Product Analyst, Business Analyst | "Business Analyst" lá fora pode ser levantamento de requisitos, não dados; leia a descrição |
| Analista de BI | BI Analyst, BI Developer, Analytics Engineer | Analytics Engineer = modelagem com SQL/dbt; título relativamente recente — confira a demanda em vagas do país-alvo |
| Cientista de dados | Data Scientist (Product/Analytics ou Machine Learning) | Em big tech, "Data Scientist" muitas vezes é analytics com estatística e experimentos, não modelos |
| Engenheiro de dados | Data Engineer (Junior → Senior → Staff) | Mais próximo de engenharia de software; mais vagas remotas que DS |
| Engenheiro de ML / IA | Machine Learning Engineer, ML Ops Engineer, AI Engineer, Applied Scientist | "AI Engineer" (aplicações com LLM): o escopo muda muito de empresa para empresa — leia a descrição da vaga |
| Pesquisador | Research Scientist | Costuma exigir doutorado e publicações |

## Viabilidade por rota
| Rota | Viabilidade | Por quê |
|---|---|---|
| Remoto a partir do Brasil (contractor/EOR) | alta (engenharia de dados, analytics engineer), média (analista, DS) | Engenharia de dados é trabalho bem definido e assíncrono. Analista e DS dependem de contexto de negócio e comunicação, empresas preferem fuso e inglês fortes |
| Relocação com visto patrocinado | média | Ocupações de dados/TI aparecem em listas de ocupações qualificadas (ex.: Irlanda lista analistas e estatísticos especializados em *big data analytics* na Critical Skills Occupations List; Reino Unido inclui *data engineers* nas ocupações elegíveis ao Skilled Worker). Confira a lista vigente do país-alvo. Mais fácil para engenheiro de dados/ML com diploma em exatas |
| Freelance / clientes diretos | média-baixa | Funciona para dashboards (Power BI/Looker), pipelines pequenos, automação; projetos de DS "de ponta a ponta" por freelance são raros e mal definidos |
| Outras | variável | Mestrado no exterior em Data Science/estatística é rota comum para relocação (e cara). Transferência interna em multinacional. Cidadania europeia por descendência remove a barreira do visto (na Itália, o Decreto-Lei 36/2025, convertido na Lei 74/2025, limitou o reconhecimento para quem nasceu fora e tem outra cidadania — ver esteri.it) |

Honestidade: "cientista de dados júnior" remoto internacional é uma das buscas mais disputadas. Se a pessoa é iniciante, o caminho mais realista costuma ser analista ou engenheiro de dados primeiro.

## Credenciais e regulamentação
- Nenhuma das funções é regulamentada nos destinos comuns. Não há licença.
- Estatístico é profissão regulamentada no Brasil (CONRE), mas isso não se transfere e não é exigido lá fora.
- Diploma em exatas (estatística, computação, engenharia, matemática, economia) ajuda muito em visto e em filtro de RH, especialmente para DS/ML. Avaliação de diploma: anabin (Alemanha), WES (EUA/Canadá, pago).
- Trabalho com dados pessoais de europeus exige conhecer GDPR; com dados de saúde nos EUA, HIPAA. Experiência com LGPD é ponte útil para explicar.

## Palavras-chave para LinkedIn e currículo
- **Base:** SQL (sempre), Python (pandas, NumPy), Excel, estatística, A/B testing, experimentation.
- **BI/visualização:** Power BI, Tableau, Looker / Looker Studio, Metabase, data modeling, dimensional modeling, star schema, KPIs, dashboards.
- **Engenharia de dados:** ETL/ELT, dbt, Airflow, Spark, Kafka, Snowflake, BigQuery, Redshift, Databricks, data lake / lakehouse, data quality, orchestration, Terraform.
- **DS/ML:** scikit-learn, XGBoost, PyTorch, TensorFlow, forecasting, causal inference, recommendation systems, NLP, feature engineering.
- **MLOps/IA:** MLflow, model deployment, model monitoring, Docker, Kubernetes, LLM, RAG, vector databases, evaluation.
- **Negócio:** product analytics, funnel analysis, retention, cohort analysis, churn, LTV, stakeholder management.
- Bullets com impacto de negócio, não com técnica: "Built churn model that informed retention campaign" é melhor que "Used XGBoost".

## Prova de competência
- **Pesa:** portfólio no GitHub com 2–3 projetos completos (pergunta de negócio → dados → análise → recomendação), README em inglês; dashboards públicos (Tableau Public, Looker Studio); artigos explicando uma análise; projeto de engenharia com pipeline rodando de verdade.
- **Certificações que pesam algo:** cloud de dados (Google Cloud Professional Data Engineer, AWS, Azure Data Engineer), Databricks, Snowflake, dbt — todas pagas. Ajudam em filtro de RH, mais para engenharia de dados.
- **Pesa pouco:** certificados de cursos introdutórios (inclusive os muito divulgados), competições Kaggle antigas sem explicação, projetos com Titanic/Iris.
- Use dados públicos com contexto real (ex.: dados abertos de governo, de transporte, de e-commerce) e explique a decisão que a análise suporta.

## Onde estão as vagas
- LinkedIn (filtro remoto + "Latin America"), Wellfound, We Work Remotely, Remotive, Himalayas.
- Plataformas de talento: Toptal, Turing, Arc.dev (confira no site de cada uma se seguem aceitando profissionais do Brasil).
- Relocação: Relocate.me, Landing.jobs, Make it in Germany.
- Comunidades: dbt Community (Slack), Locally Optimistic (comunidade de analytics), meetups de dados, Kaggle.
- Salários de referência: levels.fyi (bom para DS/DE em tech), Glassdoor.

## Processo seletivo típico
1. *Recruiter screen*: inglês, expectativa salarial, fuso, visto.
2. **SQL ao vivo** (quase universal): joins, window functions, agregações, CTEs, em 30–45 min.
3. Analista/DS: *product sense* / *metrics case* ("o engajamento caiu 10%, como você investiga?", "como mediria o sucesso desta feature?"), estatística (teste de hipótese, p-valor, poder, viés de seleção), desenho de A/B test.
4. Engenheiro de dados: modelagem de dados, desenho de pipeline, Python, às vezes *system design* de dados.
5. ML: teoria (viés/variância, métricas, overfitting), *ML system design* (ex.: sistema de recomendação), coding.
6. *Take-home*: análise de um dataset com entrega de notebook + resumo executivo. Limite seu tempo ao combinado.
7. *Behavioral* (STAR) e conversa com gestor/stakeholders.

## Como treinar
- SQL: SQLZoo, exercícios gratuitos de SQL no LeetCode e no Kaggle Learn; foque em window functions.
- Estatística e experimentos: livro gratuito "OpenIntro Statistics"; treine explicar p-valor e poder para alguém leigo, em inglês.
- Product sense: escolha um app que você usa, defina métrica norte (*north star*), métricas de guarda e um experimento; escreva em uma página.
- Engenharia de dados: monte pipeline com dados públicos (ingestão → dbt → BigQuery/DuckDB → dashboard) e publique.
- ML: Kaggle Learn (gratuito); refaça um projeto com foco em avaliação e deploy, não só acurácia.
- Grave-se explicando um projeto em 3 minutos: problema, abordagem, resultado, o que faria diferente.

## Pacote e negociação na área
- Mesmos componentes de tecnologia: base, bônus, equity, orçamento de educação, equipamento.
- Plantão pode existir em engenharia de dados (pipelines críticos). Pergunte.
- Contractor: sem férias/13º por padrão; negocie *PTO* pago e reajuste anual por escrito; consulte contador sobre impostos de PJ.
- Peça faixa cedo. Faixa "LatAm" geralmente é menor que a dos EUA; pesquise em levels.fyi.
- Créditos de cloud/ferramentas para estudo são pedidos razoáveis.

## Erros comuns de brasileiros nessa área
- Portfólio só técnico, sem pergunta de negócio nem recomendação.
- Chamar-se "cientista de dados" sem ter feito modelagem em produção; recrutador testa e a pessoa cai.
- Treinar Python e esquecer SQL, que é a etapa que mais elimina.
- Não conseguir explicar estatística em inglês simples.
- Ignorar a diferença entre DS "analytics" e DS "ML" ao se candidatar.
- Aceitar valor baixo em USD sem comparar com CLT completa (férias, 13º, FGTS) e custos de PJ.

## Fontes
- O*NET (descrições de ocupações nos EUA): https://www.onetonline.org
- ESCO (ocupações na UE): https://esco.ec.europa.eu
- Make it in Germany: https://www.make-it-in-germany.com
- Kaggle Learn: https://www.kaggle.com/learn
- OpenIntro Statistics: https://www.openintro.org
- dbt (documentação e comunidade): https://www.getdbt.com
- GDPR (texto oficial e guias da Comissão Europeia): https://commission.europa.eu
