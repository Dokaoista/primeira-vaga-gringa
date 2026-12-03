# Guia de conteúdo (para quem escreve a base de conhecimento)

A base em `knowledge/` é lida pelo agente para tomar decisões sobre a vida de alguém.
Informação errada aqui vira conselho errado. Regras:

1. **Sem números inventados.** Não escreva limiar salarial de visto, nota mínima de prova,
   taxa, alíquota ou prazo, a não ser que seja estável e amplamente conhecido. Prefira
   "há salário mínimo exigido, definido pelo governo e reajustado periodicamente — ver fonte".
2. **Fonte oficial sempre que possível.** Governo, conselho profissional, órgão regulador.
   Use só URLs que você tem certeza de que existem (domínio raiz se tiver dúvida do caminho).
3. **Marque incerteza com `[verificar]`.** O agente sabe que precisa checar esses pontos.
4. **Data.** Atualize `atualizado_em` no frontmatter quando revisar o arquivo.
5. **Sem marketing.** Não cite curso pago, mentoria paga ou "garantia". Ferramentas
   gratuitas ou oficiais primeiro; pagas só quando forem padrão de mercado e com o aviso "(pago)".
6. **Honestidade sobre viabilidade.** Se uma rota é rara ou difícil para brasileiros,
   diga. É melhor o agente desencorajar cedo do que a pessoa gastar um ano.
7. **pt-BR direto.** Termos do mercado em inglês ficam em inglês (*recruiter screen*,
   *take-home*, *sponsorship*), com explicação na primeira vez.
8. **Tamanho.** 80 a 160 linhas por arquivo. Tabela quando for comparação, lista quando for passo.
9. **Nada de dado pessoal** de pessoas reais em exemplos.

Para adicionar um país ou uma trilha, copie `knowledge/paises/_modelo.md` ou
`knowledge/trilhas/_modelo.md` e siga as seções na ordem.
