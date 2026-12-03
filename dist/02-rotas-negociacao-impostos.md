# Rotas, negociação, Brasil (PJ/impostos/câmbio) e golpes

---

## Rotas

> "Trabalhar na gringa" são vários objetivos diferentes. Escolher a rota certa vem antes de
> currículo e LinkedIn, porque muda o país, o tipo de vaga, os documentos e o prazo.

### Visão geral

| Rota | Mora onde | Vínculo típico | Precisa de visto? | Melhor para |
|---|---|---|---|---|
| R1. Remoto como contractor | Brasil | contrato de prestação de serviço, paga via plataforma ou transferência | não | tecnologia, dados, design, produto, marketing digital, vendas/CS remotas, finanças/bookkeeping, VA, tradução |
| R2. Remoto via EOR | Brasil | CLT com uma empresa empregadora (EOR) que atende o empregador estrangeiro | não | mesmas áreas de R1, quando a empresa prefere vínculo empregatício |
| R3. Relocação com visto patrocinado | país de destino | empregado local | sim, quase sempre ligado ao empregador | áreas em falta no destino (tecnologia, engenharia, saúde, alguns ofícios) |
| R4. Cidadania europeia / outro direito de residência | país da UE/EEE ou o país da cidadania | empregado local | não (livre circulação) | qualquer área — remove a maior barreira |
| R5. Visto por pontos / sem oferta | país de destino | busca emprego depois de chegar ou já com residência | sim, mas independente de empregador | perfis qualificados com idioma e idade/formação que pontuam (ex.: Canadá, Austrália, alguns europeus) |
| R6. Estudo → trabalho | país de destino | estudante, depois visto pós-estudo | sim | quem pode investir em mestrado/curso e quer migrar; pesquisa/academia |
| R7. Freelance / clientes diretos | Brasil ou nômade | contratos por projeto | não (R7a) / visto de nômade (R7b) | criativos, tradução, conteúdo, consultoria, design, dev |
| R8. Transferência interna | destino | mesmo empregador | sim (intra-company) | quem trabalha em multinacional no Brasil |

### Como avaliar para uma pessoa

1. **Barreira legal**: tem direito de trabalhar no destino (cidadania, residência)? Se não, R1/R2/R7a
   ou depende de patrocinador/pontos.
2. **Credencial**: a profissão exige registro no destino? Se sim, R1/R2 quase não existem para
   o núcleo da profissão; o plano começa pelo registro (ver arquivo da trilha).
3. **Idioma**: inglês B2+ abre R1/R2; idioma local abre R3/R5 fora de tecnologia.
4. **Tempo e dinheiro**: R5 e R6 exigem caixa (provas, taxas, mudança, meses sem renda).
5. **Família**: R3–R6 envolvem visto de dependentes, escola, trabalho do cônjuge.
6. **Objetivo real**: renda em moeda forte (R1/R2/R7) × morar fora (R3–R6, R7b) × os dois em sequência.

Sequência comum e realista para muitos perfis de áreas digitais: **R1/R2 primeiro** (experiência
internacional, inglês no dia a dia, renda em moeda forte) → **R3/R5 depois**, com histórico que
facilita patrocínio ou pontuação.

### R1 — Contractor remoto (detalhes)

- Vagas: filtros "Remote" + "LATAM/Brazil/Americas/Anywhere"; empresas dos EUA e Canadá
  dominam pelo fuso; Europa também contrata, com menos sobreposição de horário.
- Pagamento: transferência internacional ou plataformas de contractor (Deel, Remote, Oyster,
  Payoneer, Wise...). Custos: spread de câmbio e tarifas.
- Sem 13º, férias, FGTS, plano de saúde ou estabilidade, a não ser que negociados.
  Compare ofertas com `scripts/oferta.py`.
- Estrutura no Brasil: ver `brasil-pj-impostos.md`.
- Atenção a "remote" que na verdade exige residência no país da empresa ("remote — US only").

### R2 — EOR (Employer of Record)

Empresa estrangeira contrata por meio de um EOR com entidade no Brasil; a pessoa vira CLT do
EOR (com 13º, férias, FGTS), recebendo em reais. Mais estável que R1; o valor bruto costuma ser
menor porque a empresa paga os encargos. Bom para quem valoriza CLT.

### R3 — Relocação com patrocínio

- A empresa precisa estar habilitada a patrocinar (vários países têm registro público — ver
  arquivo do país) e geralmente há salário mínimo exigido para o visto.
- Recrutadores filtram cedo: diga a situação de visto de forma objetiva.
- Pacote de relocação é negociável (ver `negociacao.md`).

### R4 — Cidadania europeia

Se a pessoa tem ou pode ter cidadania (descendência italiana, portuguesa, espanhola, alemã, etc.),
isso pode valer mais que qualquer outra ação do plano. Regras e prazos mudaram em vários países
recentemente — ver `paises/uniao-europeia.md` e confirmar no consulado/fonte oficial.

### R5 — Pontos / busca de emprego

Programas que dão residência ou permissão de busca de emprego sem oferta prévia (ex.: Express
Entry no Canadá, skilled visas na Austrália, Chancenkarte na Alemanha, vistos de procura de
trabalho em Portugal). Exigem idioma, avaliação de diploma e dinheiro. Ver arquivos dos países.

### R6 — Estudo

Funciona quando o curso tem valor no mercado de destino e o país tem visto pós-estudo. É caro;
avalie bolsas e o custo total. Ver `trilhas/pesquisa-academia.md`.

### R7 — Freelance

- R7a: clientes estrangeiros morando no Brasil (plataformas + prospecção direta + indicação).
- R7b: visto de nômade digital — exige renda mínima comprovada do exterior; não é visto de
  trabalho para empregador local. Atenção à residência fiscal.

### R8 — Transferência interna

Trabalhar numa multinacional no Brasil e pedir mobilidade. Lento, mas com baixo risco; vale
para quem já está em empresa global.

---

## Negociação

### Princípios

1. **Tenha os números antes**: faixa de mercado (2–3 fontes), piso calculado (`scripts/oferta.py`),
   alvo e âncora. Sem isso, a pessoa aceita a primeira oferta ou ancora no salário brasileiro.
2. **Adie o número na triagem quando possível**: "I'd like to learn more about the scope first.
   Could you share the budgeted range for this role?" Se insistirem, dê uma **faixa** cujo piso
   já é bom para você.
3. **Nunca use o salário atual no Brasil como referência.** Fale em valor de mercado da função.
4. **Peça por escrito** e peça tempo (2–5 dias úteis).
5. **Negocie o pacote**, não só a base, e peça tudo de uma vez (não em rodadas picadas).
6. **Tom colaborativo**: entusiasmo + dados + pedido específico.
7. **Honestidade**: não invente oferta concorrente nem detalhe que não existe.

### Alavancas

| Alavanca | Comum em | Observação |
|---|---|---|
| Base (mensal/anual) | todos | a principal; reajuste anual previsto? |
| Moeda do contrato | contractor | contrato em USD/EUR protege do câmbio |
| Quem paga taxas | contractor | taxa da plataforma e de transferência pode ser da empresa |
| Dias de folga **pagos** | contractor | muitas propostas de contractor não pagam folga; peça (ex.: 20+ dias + feriados) |
| Feriados | todos | do Brasil ou do país da empresa? |
| Bônus | empregados e alguns contractors | garantido ou discricionário? meta? |
| Signing bonus | empregados, às vezes contractor | útil quando a base está travada |
| Equity (opções/RSU) | startups/big tech | conte como zero no orçamento; entenda vesting, cliff, preço de exercício |
| Equipamento / home office | remoto | valor único ou periódico; de quem é o equipamento |
| Saúde | empregado; contractor via stipend | stipend mensal para plano de saúde no Brasil |
| Educação / certificação / idioma | todos | budget anual |
| Internet/coworking | remoto | stipend |
| Relocation package | relocação | passagens (família), moradia temporária, mudança, custos de visto/advogado, ajuda com escola |
| Data de início e aviso prévio | todos | tempo para sair bem do emprego atual |
| Título/nível | todos | o título define a próxima negociação |
| Revisão em 6 meses | todos | revisão de salário atrelada a metas |

### Roteiros (adapte)

**Contraproposta por e-mail**
> Hi <Name>, thank you for the offer — I'm excited about <specific thing> and the team.
> Based on my research for <role> roles hiring remotely in <region> and the scope we discussed
> (<1 key point>), I was expecting a base closer to <number + currency + period>.
> I'd also like to ask about <1–2 levers, e.g. 20 paid days off and an equipment budget>.
> If we can get there, I'm ready to move forward. Happy to discuss on a call.

**Pergunta de pretensão na triagem**
> I'm flexible and more focused on the overall fit. Could you share the range budgeted for the
> role? … Based on the market for this role, I'm targeting <range>, depending on the full package.

**Oferta abaixo do piso**
> I really appreciate it. To be transparent, the number is below what I can accept for a
> <contract type> role, considering <costs/no paid leave/etc.>. Is there flexibility to reach <number>?

**Prazo curto ("exploding offer")**
> I'm very interested. Could I have until <date> to review the contract carefully? I want to
> make sure I can commit fully.

### Contrapropostas do emprego atual

Se a pessoa avisar que está saindo e o atual cobrir: pese o motivo original da busca. Dinheiro
resolve pouco se o motivo era carreira internacional, idioma ou moeda forte.

### Depois de fechar

Confirme tudo no contrato (ver checklist em `gringa-oferta`) antes de pedir demissão.

---

## Brasil: PF, PJ, câmbio, impostos e saída definitiva

> **Isto não é consultoria tributária.** É um mapa para a pessoa entender as opções e chegar
> ao contador com as perguntas certas. Regras e alíquotas mudam — a reforma do IR e a reforma
> tributária do consumo estão em transição a partir de 2026. Fatos conferidos em fontes oficiais
> em 03/12/2026; mesmo assim, confirme com contador ou na Receita Federal antes de agir.

### 1. Morando no Brasil e trabalhando para empresa de fora

#### Opção A — EOR (CLT)
A empresa estrangeira contrata via *Employer of Record* com entidade no Brasil. A pessoa é CLT
do EOR: holerite, 13º, férias, FGTS, INSS e IR na fonte. Simples de operar; normalmente o bruto é
menor porque os encargos saem do orçamento da empresa.

#### Opção B — Pessoa física (carnê-leão)
Recebe como PF e recolhe IR mensalmente pelo carnê-leão (tabela progressiva, alíquota marginal
máxima de 27,5%). Desde janeiro de 2026, a Lei 15.270/2025 criou uma redução que zera o IR mensal
para rendimentos tributáveis até R$ 5.000 e o reduz parcialmente até R$ 7.350 — faixas atualizadas
nas tabelas da Receita Federal. Pode/deve
contribuir ao INSS como contribuinte individual para ter cobertura previdenciária.
Prático para valores baixos ou trabalhos pontuais; em renda alta costuma pesar mais que PJ.

#### Opção C — Pessoa jurídica
Abre empresa e emite nota fiscal de **exportação de serviços**.
- **MEI**: só para ocupações da lista oficial e com teto de faturamento baixo; a maioria das
  atividades intelectuais/técnicas (programação, consultoria, design de produto etc.) **não**
  pode ser MEI. Confira a ocupação/CNAE na lista oficial (Anexo XI da Resolução CGSN 140/2018,
  no Portal do Simples Nacional) — programador, tradutor e consultor, por exemplo, não constam.
- **Simples Nacional**: comum para contractors. Pontos para discutir com o contador:
  - **Anexo III × Anexo V e Fator R**: várias atividades de serviços intelectuais caem no Anexo V
    (alíquota inicial mais alta), mas são tributadas pelo Anexo III se a folha de pagamento
    — incluindo pró-labore — for ≥ 28% da receita dos últimos 12 meses. Por isso muitos
    contadores ajustam o pró-labore.
  - **Receita de exportação**: no Simples, a parcela relativa a ISS, PIS e COFINS não incide sobre
    receita de exportação de serviços, quando os requisitos são atendidos (ex.: resultado do serviço
    verificado no exterior, ingresso de divisas) — LC 123/2006, art. 18, § 14; e LC 116/2003, art. 2º.
    Confirme o enquadramento da sua atividade com o contador.
  - Pró-labore tem INSS e pode ter IR; lucro distribuído historicamente era isento — **a reforma do
    IR (Lei 15.270/2025) criou, a partir de 2026, retenção de 10% na fonte sobre lucros e dividendos
    acima de R$ 50 mil no mês pagos por uma mesma empresa a uma mesma pessoa física, e um imposto
    mínimo anual (até 10%) para quem recebe mais de R$ 600 mil no ano**. Resultados até 2025 com
    distribuição aprovada até 31/12/2025 têm regra de transição — detalhe com o contador.
- **Lucro Presumido**: pode compensar em faturamento mais alto, especialmente com exportação.
  Comparar com o contador.
- Escolha de CNAE, município (ISS) e contador que já atende exportação de serviços faz diferença.

#### Reforma tributária do consumo
CBS e IBS substituem gradualmente PIS/COFINS/ISS/ICMS entre 2026 e 2033 (LC 214/2025; em 2026, fase
de teste com IBS de 0,1%). Exportação de serviços é imune a IBS e CBS (LC 214/2025, art. 79), e
empresa do Simples pode optar por recolher IBS/CBS pelo regime regular (art. 41, § 3º). Discuta com
o contador como isso afeta a sua atividade em cada ano da transição.

#### Perguntas para levar ao contador
1. Para a minha atividade e faturamento previsto, PF, Simples (Anexo III/V) ou Presumido?
2. Qual CNAE? Minha atividade pode usar Fator R? Qual pró-labore mínimo para isso?
3. Como emitir a nota de exportação e comprovar o ingresso das divisas?
4. Como fica a distribuição de lucros com as regras de dividendos a partir de 2026?
5. Quanto custa a contabilidade mensal e a abertura?
6. Como fica INSS/aposentadoria no meu caso?

### 2. Recebendo o dinheiro (câmbio)

- Formas: transferência bancária internacional (SWIFT), plataformas de contractor (Deel, Remote...)
  e fintechs de recebimento/câmbio. Compare **spread + tarifa fixa + tarifa da plataforma**
  num valor real (ex.: 1 mês de pagamento), não só a "taxa zero" anunciada.
- IOF: a alíquota varia por tipo de operação. No câmbio de ingresso de receitas de exportação de
  serviços é zero (Decreto 6.306/2007, art. 15-B, I); outras operações têm alíquotas próprias, alteradas
  em 2025. Confira com o banco/corretora como a operação será classificada no contrato de câmbio.
- Contrato em moeda forte protege do câmbio; receber em BRL transfere o risco para a pessoa.
- Sem FGTS/13º/férias pagas: monte reserva de emergência (meta comum: 6 meses de custo de vida)
  e considere plano de saúde e previdência por conta própria.

### 3. Conta, empresa ou investimentos no exterior

- Conta e bens no exterior precisam ser declarados no IR (bens e direitos). Acima de certos
  valores há também a declaração de Capitais Brasileiros no Exterior ao Banco Central (CBE anual:
  ativos no exterior a partir de US$ 1 milhão em 31 de dezembro — ver página do BC).
- **Lei 14.754/2023**: mudou a tributação de aplicações financeiras no exterior e de empresas no
  exterior controladas por pessoa física residente no Brasil (em muitos casos, tributação anual
  dos lucros mesmo sem distribuição). "Abrir uma LLC lá fora para pagar menos imposto" **não é um
  atalho simples**: gera obrigações no Brasil e no país da empresa (ex.: LLC americana de estrangeiro
  tem declarações próprias e multas altas por omissão). Avalie com contador especializado.

### 4. Se mudar do Brasil (relocação)

- **Saída definitiva**: Comunicação de Saída Definitiva do País e Declaração de Saída Definitiva
  à Receita, para deixar de ser residente fiscal no Brasil e evitar dupla tributação/obrigações
  indevidas. A Comunicação vai até o último dia de fevereiro do ano seguinte à saída; a Declaração
  de Saída Definitiva é entregue no prazo da declaração de IR do ano seguinte. Sem a Comunicação,
  quem sai em caráter temporário passa a não residente após 12 meses consecutivos fora (gov.br).
- **Acordos para evitar bitributação**: o Brasil tem com alguns países e não com outros
  (ex.: não há acordo amplo de imposto de renda com os EUA; o acordo com a Alemanha está
  sem efeito desde 1º/1/2006). Lista atualizada na página de acordos da Receita Federal.
- **Previdência**: o Brasil tem acordos previdenciários com vários países (ex.: Portugal, Espanha,
  Itália, Alemanha, Japão, Canadá, EUA) que permitem somar tempo de contribuição (lista de acordos
  em vigor e regras no gov.br/INSS).
- Bens, aluguel e investimentos que ficam no Brasil continuam com tributação específica para não residente.
- Conselho profissional (CRM, CREA, CRC...): manter ou suspender registro? Avalie custo × plano de volta.

### Fontes

- Receita Federal: https://www.gov.br/receitafederal
- Portal do Simples Nacional: https://www8.receita.fazenda.gov.br/SimplesNacional/
- Portal do Empreendedor (MEI): https://www.gov.br/empresas-e-negocios/pt-br/empreendedor
- INSS — acordos internacionais: https://www.gov.br/inss/pt-br/direitos-e-deveres/acordos-internacionais
- Banco Central — Capitais Brasileiros no Exterior: https://www.bcb.gov.br/estabilidadefinanceira/cbe
- Tabelas do IR (2026): https://www.gov.br/receitafederal/pt-br/assuntos/meu-imposto-de-renda/tabelas/2026
- Comunicar saída definitiva do país: https://www.gov.br/pt-br/servicos/comunicar-saida-definitiva-do-pais
- Acordos para evitar a dupla tributação: https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/legislacao/acordos-internacionais/acordos-para-evitar-a-dupla-tributacao
- Lei 15.270/2025 (reforma do IR): https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15270.htm
- LC 214/2025 (IBS/CBS): https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm
- Lista de ocupações do MEI (Anexo XI): https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/manual/Anexo_XI.pdf

---

## Golpes e sinais de alerta

Quem busca vaga fora é alvo: está ansioso, aceita processo remoto e não conhece as empresas.

### Sinais de golpe de vaga

- Pedem **pagamento** para processo, treinamento, equipamento, visto, "taxa de agência" ou "garantia".
  (Em vários países é ilegal agência cobrar do candidato; confirme a regra local.)
- Oferta **sem entrevista real** ou entrevista só por chat (Telegram, WhatsApp, Signal).
- **Cheque ou transferência adiantada** para comprar equipamento "e devolver a diferença".
- Pedem **documentos sensíveis cedo**: passaporte, dados bancários, CPF, selfie com documento antes da oferta formal.
- E-mail de domínio genérico (gmail/outlook) dizendo ser de empresa grande; domínio parecido com o real.
- Salário muito acima do mercado para pouca exigência; urgência artificial ("responda hoje").
- Vaga de "reenvio de pacotes", "processamento de pagamentos" ou "tarefas por comissão em app" — clássicos de fraude e lavagem.
- Recrutador que não aparece no LinkedIn da empresa ou com perfil recém-criado.

**Como checar:** domínio do e-mail × site oficial; página de carreiras da empresa lista a vaga?
pessoa existe no LinkedIn e trabalha lá há tempo? Pesquise "<empresa> recruitment scam".

### Golpes de imigração

- "Visto garantido" ou "emprego garantido no exterior" mediante pagamento.
- Intermediário que pede para mentir em formulário ou usar documento falso — risco de proibição
  de entrada por anos.
- Consultor sem registro cobrando por algo que o site oficial faz de graça. Em alguns países só
  profissionais registrados podem dar consultoria migratória (ex.: no Canadá, o College of Immigration
  and Citizenship Consultants — college-ic.ca; na Austrália, o Office of the Migration Agents
  Registration Authority — mara.gov.au). Use sempre o site oficial do governo.

### Riscos que não são golpe, mas custam caro

- **Vaga fantasma (ghost job):** publicada sem intenção real de contratar agora. Sinais: repostada
  há meses, descrição genérica, ninguém responde. Não é culpa sua; diversifique fontes e use indicação.
- **"Remote" que exige residência** em outro país — leia a vaga inteira.
- **Contractor disfarçado:** todas as obrigações de empregado sem nenhuma proteção; negocie
  folga paga, aviso prévio e moeda.
- **Overemployment** (vários empregos simultâneos escondidos): pode violar cláusula de exclusividade
  e gerar rescisão e dano à reputação. Leia o contrato.
- **Serviços pagos de "garantia de vaga"**: avalie com ceticismo — peça os termos da garantia por
  escrito, as condições que anulam o reembolso e casos verificáveis. Grande parte do método é
  pública e pode ser executada com este repositório e uma comunidade.

### Se caiu em golpe

Pare o contato, não envie mais dinheiro/documentos, avise o banco, registre boletim de ocorrência
(delegacia de crimes cibernéticos/online), denuncie a vaga na plataforma e alerte a comunidade.
