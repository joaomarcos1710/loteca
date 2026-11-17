# Projeto Loteca: briefing para revisão externa

> Texto escrito para pedir opinião a outras IAs. **Seja crítico.** Quero saber o que está errado, frágil ou faltando, e não elogios. Se discordar de algum número, diga por quê.

## 1. O que é

A **Loteca** é a loteria esportiva da Caixa (Brasil). Cada concurso tem **14 jogos de futebol**, e você marca 1 (mandante), X (empate) ou 2 (visitante) em cada um.
- **Preço:** R$ 2,00 por combinação. Um **duplo** (2 resultados no mesmo jogo) multiplica o custo por 2, e um **triplo** (os 3) multiplica por 3.
- **Prêmio:** 55% da arrecadação vai para os prêmios. **70%** disso é para quem faz 14 acertos e **10%** para quem faz 13; o resto vai para fundos de acumulação e de concursos especiais. Há IR de 30% acima de cerca de R$ 2,3 mil.
- **Sem acertador de 14:** num concurso regular, o prêmio acumula. Só nos concursos especiais ou de distribuição obrigatória ele vai para quem fez 13.
- **Expectativa:** o retorno histórico do apostador médio é de **0,28 por real** (concursos 1000 a 1279). É um jogo de valor esperado negativo, e o projeto parte disso.

**Objetivo do projeto:** não é "ganhar dinheiro". É **montar o volante com base em evidência, registrar tudo e medir ao longo do tempo se o método tem alguma vantagem** sobre o mercado e sobre a multidão. É um hobby com disciplina de pesquisa.

## 2. Pipeline semanal

1. **Grade:** os 14 jogos, as datas e o prazo, tirados da Caixa e de sites especializados.
2. **Probabilidades:** **média de várias fontes de mercado**, removendo a margem das casas (método de Shin; os métodos proporcional e potência servem de checagem).
   - **Fontes:** Kalshi e Polymarket (mercados de previsão via API pública), bet365 e outras casas citadas em sites, e a "Bolsa" do Vovoteca (um site de comunidade).
   - **Dispersão:** registro a diferença entre as fontes. Se passa de 3 p.p., trato como sinal de notícia ou de mercado pouco líquido.
3. **Multidão:** a enquete de um site de comunidade (VovoEnquete, de 500 a 2.000 votos) e o Sofascore. Serve para estimar o **rateio**, isto é, quantas pessoas vão dividir o prêmio.
4. **Ajustes por notícia:** no máximo ±7 p.p. por resultado, com fonte, data e motivo registrados.
5. **Fronteira de estruturas:** o script enumera todas as combinações de duplos e triplos até **R$ 600** e mostra P(14), P(≥13), custo e P(14) por real. Estruturas **dominadas** são descartadas (dominada = existe outra mais barata com P(14) maior). A premissa é que os jogos são independentes.
6. **Cartão:** a escolha final é humana, perto do fechamento.
7. **Apuração:** guardo os resultados e calculo log loss e Brier do mercado, da multidão e da taxa-base (45/26/29) por concurso.

## 3. Sinais definidos (todos ainda em teste)

- **Zebra:** resultado com 0 a 12% de probabilidade de mercado. Só considero "zebra com evidência" se houver **2 de 4 sinais**:
  1. divergência de 3 p.p. ou mais em relação ao mercado;
  2. notícia confirmada que enfraquece o favorito;
  3. contexto estrutural medido;
  4. movimento de odds.
- **Público inflado:** a multidão marca o resultado 10 p.p. ou mais acima do mercado. É sinal de **rateio**, não de probabilidade.
- **Valor escondido:** o mercado dá 15% ou mais, e a multidão marca bem menos (razão ≥ 1,25 ou diferença ≥ 8 p.p.).
- **Par-moeda:** quando o 2º e o 3º resultados estão a menos de 2 p.p. um do outro, o par do duplo é decidido por evidência ou pela menor concentração da multidão.

## 4. Ferramentas

- **Python:** modelo de probabilidades, fronteira de estruturas, banco em CSV e avaliação.
- **Volante web:** uma página HTML com banco compartilhado. Tem abas para o volante, os cartões, o acompanhamento ao vivo, a estimativa de rateio, as fontes por jogo, a avaliação e um **diário** com gráficos e anotações.
- **Painel de agentes de LLM em "modo sombra":** 5 personalidades (notícias, motivação, contrário à multidão, cético, estatístico) gravam ajustes antes dos jogos.
  - Esses ajustes **não entram no cartão** até que, em 30 concursos, mostrem ganho de Brier com |t| > 2.
- **Disputa "humano × IA × bolão do site":** a cada concurso comparo acertos, P(14) por real e caixa acumulado.

## 5. Regras de disciplina ("contrato anti-tilt")

- Teto de R$ 600 por concurso.
- Nenhuma mudança de método por causa de um concurso só. A revisão é a cada 10 concursos.
- **Nenhuma conclusão antes de 30 concursos apurados.**
- Nunca escolher zebra por pagar mais ou por ser impopular.
- Não contornar sites que bloqueiam acesso automatizado.

## 6. O que os dados mostram até agora (amostra minúscula)

- **Concurso 1282:**
  - log loss do mercado **0,725**, da multidão 0,842 e da taxa-base cerca de 1,10;
  - o melhor cartão fez 13 acertos.
- **A projeção de rateio errou feio:** com a premissa de independência, previu 6,6 ganhadores de 14, e houve **162**. A multidão escolhe de forma correlacionada: todo mundo vai nos mesmos favoritos.
- **Mercado × multidão nos jogos em que discordam** (21 casos):
  - **Público inflado:** 7 casos, saiu 1. O mercado esperava 2,3 e a multidão, 3,4.
  - **Valor escondido:** 14 casos, saíram 6. O mercado esperava 5,1 e a multidão, 3,2.
  - Até aqui o mercado chegou mais perto nos dois sinais, mas isso não é conclusivo.
- **Outros estudos:**
  - num conjunto de cerca de 20 mil jogos europeus, as odds estão bem calibradas;
  - um modelo Dixon-Coles próprio **perdeu** para o mercado (skill de −4,35%).

## 7. Limitações que já conheço

- **Amostra:** são 2 concursos completos no banco. Tudo é ruído por enquanto.
- **Independência:** P(14) supõe jogos independentes, o que é razoável para os resultados, mas **falso para a multidão**. Por isso o E[prêmio] calculado não é confiável.
- **A multidão é medida por uma enquete** de um público específico, que não é o apostador médio da Caixa.
- **O "valor" possível é só no rateio:** a probabilidade vem do mercado, e é difícil bater o mercado.
- **Valor esperado negativo em qualquer estrutura.** Gastar mais compra chance absoluta, não eficiência.

## 8. Perguntas para você

1. **Objetivo:** maximizar P(14) por real, maximizar E[prêmio] ou maximizar a utilidade (prêmio grande raro)? Qual faz mais sentido aqui, e como otimizar diretamente?
2. **Rateio:** como modelar a correlação das escolhas da multidão para prever o número de ganhadores? Existe literatura sobre loterias pari-mutuel ou "contrarian" (loterias esportivas, Lotto, bolões de futebol americano) que se aplique?
3. **Avaliação:** com cerca de 30 concursos (420 jogos), que teste estatístico detecta vantagem real? Quantos concursos seriam necessários para detectar 1% de ganho de log loss?
4. **Fontes:** a média simples de Kalshi, Polymarket e casas é a melhor agregação? Deveria pesar pela liquidez ou usar a Pinnacle como âncora?
5. **Sinais:** público inflado, valor escondido e o critério de zebra fazem sentido? Que sinal mensurável está faltando (escalações confirmadas, rotação no meio da semana, xG)?
6. **Agentes de LLM:** vale manter o painel em modo sombra, ou é desperdício por serem o mesmo modelo com os mesmos dados?
7. **Pontos cegos:** que erro de raciocínio, viés ou risco (financeiro ou comportamental) você vê neste projeto?
8. **Prioridades:** se você pudesse mudar uma única coisa, qual seria?
