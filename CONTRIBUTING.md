# Contribuindo

Obrigado por querer ajudar. O projeto primeira-vaga-gringa existe para que ninguém precise pagar
caro por um método que é, em grande parte, conhecimento público. Ele só continua útil se a
comunidade mantiver a base em dia e trouxer o que aprendeu na prática.

Não precisa ser especialista nem programador. Se você conhece bem um país, uma profissão ou uma
etapa do processo, já tem algo a acrescentar.

## O que mais ajuda, em ordem

1. **Corrigir informação desatualizada** (visto, prova de idioma, órgão de registro, portal
   que acabou) — com link da fonte oficial no PR. Comece pelos itens ainda marcados com
   `[verificar]` (`grep -rn "\[verificar" knowledge`); o que já foi conferido, e onde, está em
   [`docs/verificacao-2026-12.md`](docs/verificacao-2026-12.md).
2. **Novo país** — copie `knowledge/paises/_modelo.md` para `knowledge/paises/<pais>.md`.
3. **Nova trilha (área profissional)** — copie `knowledge/trilhas/_modelo.md`.
4. **Melhorias no harness**: skills (`skills/*/SKILL.md`), comandos (`prompts/`), scripts
   (`scripts/`), testes e suporte a outros agentes ou plataformas de chat. Para mudança grande,
   abra uma issue antes, para alinharmos a ideia.
5. **Relato anonimizado** do que funcionou ou não no seu processo (abra uma issue). Vale também
   dizer onde o mentor errou, foi genérico demais ou deu um conselho ruim.

## Como mandar

- **Issue:** para erro, ideia, dúvida ou relato. Diga o arquivo e, se for fato, a fonte.
- **PR:** um assunto por PR, com descrição curta do que mudou e por quê. Pode editar pelo site
  do GitHub mesmo (botão de lápis no arquivo).
- Na dúvida entre issue e PR, abra a issue.

## Regras de conteúdo

Leia [`docs/guia-de-conteudo.md`](docs/guia-de-conteudo.md). Em resumo: sem número inventado,
fonte oficial, `[verificar]` quando houver dúvida, sem propaganda de curso/mentoria paga,
honestidade sobre viabilidade, pt-BR direto, nenhum dado pessoal real.

## Antes do PR

```bash
python3 scripts/build_bundle.py            # atualiza dist/
python3 -m unittest discover -s tests -v   # testes (estrutura, referências, scripts)
```

Os testes conferem frontmatter das skills, seções obrigatórias da base de conhecimento,
referências internas quebradas e se `dist/` está atualizado.

## Skills

- Formato [Agent Skills](https://agentskills.io/specification): pasta com `SKILL.md`,
  `name` igual ao nome da pasta, `description` dizendo o que faz **e quando usar** (≤ 1024 caracteres).
- Caminhos para `knowledge/`, `templates/` e `scripts/` são relativos à raiz do repositório.
- Dados da pessoa sempre em `perfis/<slug>/`.
