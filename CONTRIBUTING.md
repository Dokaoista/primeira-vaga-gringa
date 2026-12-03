# Contribuindo

Obrigado! O que mais ajuda, em ordem:

1. **Corrigir informação desatualizada** (visto, prova de idioma, órgão de registro, portal
   que acabou) — com link da fonte oficial no PR.
2. **Novo país** — copie `knowledge/paises/_modelo.md` para `knowledge/paises/<pais>.md`.
3. **Nova trilha (área profissional)** — copie `knowledge/trilhas/_modelo.md`.
4. **Melhorias nas skills** (`skills/*/SKILL.md`) e nos scripts.
5. **Relato anonimizado** do que funcionou ou não no seu processo (abra uma issue).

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
