# Briefing para a Muse (e outras IAs): projeto Loteca

Cole o texto abaixo no início da conversa.

---

**Contexto.** Estou montando, toda semana, o volante da **Loteca** (loteria esportiva da Caixa Econômica Federal, Brasil). São **14 jogos por concurso**. Em cada jogo marco 1 (mandante), X (empate) ou 2 (visitante). Posso marcar **duplo** (2 resultados) ou **triplo** (3) em alguns jogos. A aposta mínima custa R$ 4 (1 duplo) e cada combinação custa R$ 2. Prêmio principal: acertar os **14** (a faixa de 13 paga muito menos). Sem ganhador de 14 no concurso regular, o prêmio acumula.

**Meu objetivo.** Estimar a probabilidade 1/X/2 de cada jogo com a melhor evidência pública, escolher onde cobrir (duplos e triplos) dentro do orçamento e **medir ao longo do tempo** se o método tem alguma vantagem sobre o mercado. Não espero lucro: o valor esperado da Loteca é negativo. Não quero palpite "de intuição".

**Como eu trabalho.**
- A base das probabilidades é a **média de mercados** (casas de apostas e mercados de previsão), com a margem removida. Não tenho como bater o mercado em cada jogo; uso notícia só para decidir onde cobrir, não para mexer nas probabilidades.
- Calculo P(14) = produto das probabilidades cobertas em cada jogo (jogos independentes) e comparo estruturas de duplos e triplos por custo.
- Guardo tudo (odds, notícias, resultados) para avaliar depois, com log loss e Brier, e comparo com mercado puro. Preciso de pelo menos 30 concursos antes de concluir qualquer coisa.

**O que preciso de você.** Informação **factual, atual e com fonte** sobre cada jogo:
1. Desfalques e suspensões **confirmados** (com data e link).
2. Dúvidas e escalação provável (diga que é projeção da imprensa).
3. Rotação ou poupança (time já classificado ou eliminado, declaração do técnico, calendário apertado, viagem).
4. Contexto estrutural: mando alterado, campo neutro, clima, sequência recente, o que está em jogo.
5. Notícia de última hora (diga se é confirmada ou rumor).

**Regras de resposta.**
- Separe sempre **fato confirmado**, **estimativa** e **opinião**.
- Se não achar, escreva "não encontrei". **Não invente** lesão, placar, odd ou fonte.
- **Não dê palpite nem probabilidade**: isso eu calculo. Se citar odds, informe a casa, o horário da consulta e o link.
- Sempre com link e data. Aviso: fontes que só repetem o mercado não contam como independentes.
- Se perceber que o preço de algum mercado parece fraco (pouco volume), me diga.

**Formato.** Uma seção por jogo, no máximo 6 linhas, na ordem da grade. Responda em português do Brasil.
