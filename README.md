# primeira-vaga-gringa

**Mentor de carreira internacional open-source.** Um harness de agente de IA que entrevista
você, escolhe a rota viável, monta o plano e acompanha a execução semana a semana até o
contrato — para **qualquer profissão**, não só dev.

Funciona no Claude Code, Codex, Cursor, Gemini CLI, Copilot, OpenCode e pi. Também roda
**sem terminal** no ChatGPT, Claude.ai ou Gemini.

> Mentorias pagas de "vaga na gringa" costumam cobrar dezenas de milhares de reais por um
> protocolo: posicionamento no LinkedIn, currículo por país, cover letter, preparo de entrevista,
> inglês, negociação e apoio jurídico-contábil. A maior parte desse método é conhecimento
> público e dá para executar com um agente e disciplina. Este repositório organiza esse método
> e o adapta a cada pessoa, cada área e cada objetivo.

---

## O que ele faz

| Fase | O agente... | Skill |
|---|---|---|
| 0. Diagnóstico | entrevista você, avalia 8 rotas (remoto do Brasil, EOR, relocação, cidadania europeia, pontos, estudo, freelance, transferência), mede prontidão em 8 dimensões e escreve o plano | `gringa-diagnostico` |
| 1. Posicionamento | pesquisa palavras-chave em vagas reais e reescreve o LinkedIn para você ser encontrado; define a prova pública de competência da sua área | `gringa-linkedin` |
| 2. Materiais | monta currículo mestre → versão por país (resume, CV, Lebenslauf, Europass) → versão por vaga; escreve cover letter | `gringa-curriculo` |
| 3. Busca ativa | escolhe fontes por área/país/rota, filtra vaga fantasma e golpe, mantém o tracker, escreve mensagens de networking e indicação | `gringa-busca` |
| 4. Entrevistas | pitch, banco de histórias STAR, respostas sobre salário/visto/fuso, **mock interview** em inglês com scorecard e **debrief** após cada entrevista | `gringa-entrevista` |
| Contínuo | mede seu nível de idioma, monta rotina diária, treina conversação, indica a prova certa quando visto ou registro exigem | `gringa-idiomas` |
| 5. Oferta | calcula seu piso, compara ofertas em BRL, roteiro de negociação, revisão de contrato cláusula a cláusula, mapa de PJ/impostos/câmbio | `gringa-oferta` |
| Semanal | atualiza o funil, encontra onde você trava e ajusta o plano; cuida da fase pós-contratação | `gringa-checkin` |

**Ideia central:** empresas de fora quase nunca dizem por que recusaram você. O agente cria esse
retorno: cada candidatura vai para um tracker, cada entrevista ganha um debrief e o funil mostra
em que etapa você está perdendo — LinkedIn, currículo, conversa com o RH, etapa técnica ou oferta.

### Para quem

Tecnologia, dados, design, produto, marketing, vendas/CS, finanças, operações/RH/assistente virtual,
saúde, engenharia, educação, ofícios qualificados, pesquisa/academia, tradução e áreas criativas.
Cada área tem um arquivo em [`knowledge/trilhas/`](knowledge/trilhas) com títulos em inglês,
viabilidade por rota, credenciais exigidas, palavras-chave e formato do processo seletivo.
Em profissão regulamentada (saúde, engenharia, ensino), o plano começa pelo registro no destino.

Países com guia: EUA, Canadá, Reino Unido, Irlanda, Austrália, Holanda, Alemanha, Portugal,
Espanha e um guia geral da União Europeia (Blue Card, EURES, cidadania por descendência)
em [`knowledge/paises/`](knowledge/paises).

---

## Como usar

### 1. Agente de código (recomendado)

```bash
git clone https://github.com/Dokaoista/primeira-vaga-gringa.git
cd primeira-vaga-gringa
claude        # ou: codex, cursor, gemini, opencode, pi
```

Depois diga **"oi, quero trabalhar fora"** ou use `/rota`. O agente lê o `AGENTS.md`
(`CLAUDE.md`/`GEMINI.md` apontam para ele), cria `perfis/<seu-nome>/` e começa o diagnóstico.

Comandos (Claude Code e pi):

| Comando | Para quê |
|---|---|
| `/rota` | inicia ou retoma a mentoria |
| `/vaga <link ou texto>` | elegibilidade + aderência + currículo adaptado + cover letter + tracker |
| `/mock screen <empresa>` | simulação de entrevista com scorecard |
| `/checkin <o que aconteceu>` | check-in semanal com funil e prioridades |

### 2. Instalado como pacote (skills disponíveis em qualquer pasta)

```bash
# pi
pi install git:github.com/Dokaoista/primeira-vaga-gringa

# Claude Code (plugin)
/plugin marketplace add Dokaoista/primeira-vaga-gringa
/plugin install primeira-vaga-gringa@primeira-vaga-gringa
```

Nesse modo, os dados ficam em `perfis/` na pasta em que você abrir o agente.

### 3. Sem terminal (ChatGPT, Claude.ai, Gemini)

1. Crie um Projeto (ChatGPT ou Claude) ou um GPT/Gem.
2. Cole o conteúdo de [`dist/instrucoes-chat.md`](dist/instrucoes-chat.md) no campo de instruções.
3. Envie os arquivos `dist/01-metodo.md` a `dist/05-modelos.md` como conhecimento.
4. Converse. No fim de cada sessão o agente entrega `perfil.md`, `plano.md` e o tracker
   atualizados — salve e reenvie na próxima conversa.

---

## Ferramentas determinísticas

Python 3.9+, só biblioteca padrão.

```bash
# Vaga × currículo: bloqueios de elegibilidade (local, visto, idioma, licença, anos) + palavras-chave
python3 scripts/ats_match.py perfis/exemplo-ana-ux/curriculos/eua-base.md \
        perfis/exemplo-ana-ux/curriculos/vagas/northwind-product-designer.txt

# Funil da busca: conversão por etapa, fontes que funcionam, gargalo provável
python3 scripts/funil.py perfis/exemplo-ana-ux/tracker.csv --hoje 2026-12-03

# Ofertas: líquido anual/mensal em BRL, folga não paga, piso para empatar com o emprego atual
python3 scripts/oferta.py templates/ofertas.json
```

Trecho da saída do funil no exemplo:

```
| Screen/RH feito     | 7 | 78% |
| Técnica/case/gestor | 1 | 14% |
- Gargalo principal: Screen/RH feito → Técnica/case/gestor — 14% (amostra 7).
- Fonte 'LinkedIn': 14 candidaturas e nenhuma resposta — mude a forma de usar ...
- Indicação responde 100% vs 9% da candidatura fria: aumente as mensagens de networking/indicação.
```

## Exemplos (pessoas fictícias)

- [`perfis/exemplo-ana-ux`](perfis/exemplo-ana-ux): product designer → remoto para EUA/Canadá como contractor. Perfil, plano, diário, tracker com 30 candidaturas, currículo e vaga.
- [`perfis/exemplo-carla-enfermagem`](perfis/exemplo-carla-enfermagem): enfermeira de UTI → Irlanda/Reino Unido. Mostra uma trilha regulada, com o registro antes da busca.

## Estrutura

```
AGENTS.md                 instruções do agente (CLAUDE.md e GEMINI.md importam este arquivo)
skills/                   8 skills + gringa-mentor (formato Agent Skills, SKILL.md)
prompts/                  comandos /rota /vaga /mock /checkin
knowledge/
  rotas.md                remoto, EOR, relocação, cidadania, pontos, estudo, freelance
  paises/                 um arquivo por país + _modelo.md
  trilhas/                um arquivo por área profissional + _modelo.md
  negociacao.md  brasil-pj-impostos.md  golpes.md
templates/                perfil, plano, diário, tracker, histórias STAR, debrief, currículo, mensagens, ofertas
scripts/                  ats_match.py  funil.py  oferta.py  build_bundle.py
perfis/                   seus dados (ignorados pelo git, exceto os exemplos)
dist/                     pacote para usar sem terminal (gerado por build_bundle.py)
```

## Privacidade

- `perfis/` está no `.gitignore`: seu currículo, salário e candidaturas não vão para o GitHub.
- A conversa passa pelo provedor do modelo que você usa. Não cole CPF, passaporte, dados
  bancários ou documentos — o agente não precisa deles.

## Limites (leia)

- **Não é aconselhamento jurídico, migratório ou tributário.** Visto, imposto e câmbio mudam;
  a base está datada (`atualizado_em`) e marca com `[verificar]` o que precisa de confirmação.
  O agente é instruído a conferir fontes oficiais e a indicar contador/advogado.
- Não promete vaga, prazo nem salário. Não inventa experiência.
- Um agente não substitui tudo: rede de contatos, mock com recrutador humano nativo e uma
  comunidade fazem diferença. O método indica onde buscá-los de graça.

## Contribua

Este projeto melhora com quem usa. Regra de visto muda, portal sai do ar e cada área tem
detalhes que só quem vive o processo conhece. Se você já conseguiu trabalho fora, ou está
tentando agora, sua experiência ajuda a próxima pessoa. Toda ajuda é bem-vinda:

- **Achou algo errado ou desatualizado?** Abra uma issue ou mande um PR com o link da fonte
  oficial. Os itens que ainda estão marcados com `[verificar]` são um bom ponto de partida; a
  última checagem está em [`docs/verificacao-2026-12.md`](docs/verificacao-2026-12.md).
- **Seu país ou sua área não está aqui?** Copie `knowledge/paises/_modelo.md` ou
  `knowledge/trilhas/_modelo.md` e preencha.
- **Tem ideia para o harness?** Skill nova, comando, script, suporte a outro agente, um jeito
  melhor de conduzir o diagnóstico ou a simulação de entrevista. Abra uma issue para conversar
  ou mande o PR direto.
- **Usou o mentor?** Conte numa issue o que funcionou e o que não funcionou, sem dados pessoais.
  Relato real é o que mais ajuda a calibrar o método.
- **Não programa?** A maior parte do repositório é texto em Markdown. Dá para editar pelo
  próprio site do GitHub.

Dúvidas e conversas vão nas [Discussions](https://github.com/Dokaoista/primeira-vaga-gringa/discussions);
erros e propostas, nas [issues](https://github.com/Dokaoista/primeira-vaga-gringa/issues/new/choose),
que já têm modelos. Antes do primeiro PR, leia o [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

MIT
