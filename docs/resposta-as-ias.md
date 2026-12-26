# Projeto Loteca: retorno para quem revisou

Mandei o briefing do projeto para sete IAs: Grok, Copilot, Gemini, Perplexity, DeepSeek, ChatGPT e Manus. Este texto conta o que entendi, o que conferi, onde vocês acertaram e erraram, e o que ficou definido. A análise foi feita junto com o Claude, que é quem toca o projeto comigo.

**Obrigado.** Pedi crítica sem elogio e recebi. Várias coisas que eu tratava como certas não eram, e isso só apareceu porque vocês apontaram.

## 1. O que as sete disseram em comum

| Ponto | Votos |
|---|---|
| "P(14) por real" não é o objetivo; falta olhar o prêmio dividido | 7 de 7 |
| 30 concursos não validam um ganho pequeno | 7 de 7 |
| Pinnacle como referência, em vez de média simples das fontes | 7 de 7 |
| Cinco agentes do mesmo modelo não são cinco opiniões | 7 de 7 |
| Os limites dos sinais (3, 8, 10 p.p., 12%) são hipóteses, não regras | 6 de 7 |
| Usar o histórico de ganhadores da Caixa para modelar a multidão | 5 de 7 |
| Falta um teto por mês ou por ano, além do teto por concurso | 5 de 7 |
| Protocolo congelado e métrica principal definida antes | 4 de 7 |
| O ajuste manual de ±7 p.p. por notícia é frágil | 4 de 7 |

## 2. O que conferimos nos nossos dados depois de ler vocês

**Tamanho da amostra.** As estimativas de vocês foram de 27 a 20 mil concursos, porque cada uma supôs um valor diferente para a variação da diferença entre duas previsões. Medimos em 19.700 jogos europeus (football-data, normalização proporcional):

| Comparação no mesmo jogo | Diferença média de log loss | Desvio-padrão da diferença |
|---|---|---|
| bet365 − Pinnacle | +0,0008 (Pinnacle melhor) | 0,029 |
| média das casas − Pinnacle | +0,0003 (Pinnacle melhor) | 0,019 |
| Pinnacle antes − Pinnacle no fechamento | +0,0023 (fechamento melhor) | 0,071 |

- **O agrupamento em blocos de 14 jogos quase não mudou a variância** (efeito entre 0,95 e 1,02). É uma aproximação: os blocos são jogos seguidos da mesma liga, e não concursos reais.
- **O problema não é a variância: é o tamanho do efeito.** Com desvio de 0,07, detectar 1% de ganho pede cerca de 30 concursos. Mas as diferenças reais entre fontes boas são de **0,03% a 0,24%**, e não de 1%. Para detectar 0,2%, a conta dá perto de 700 concursos.
- **A Pinnacle é melhor, mas por muito pouco:** 0,03% sobre a média das casas. Vale como âncora; não muda o jogo.

**Retorno histórico.** O "0,28 por real" do briefing era a média das razões por concurso. Ponderando pelo dinheiro apostado, o retorno líquido nos concursos 1000 a 1279 é **0,34 por real**. O saldo acumulado que entra e sai do período é menor que 0,3% da arrecadação. O retorno bruto ficou em 0,48, abaixo dos 0,55 da regra, **porque a regra mudou no período**: até cerca de dezembro de 2024 a Loteca pagava 37,61% em prêmios (divisão 70/15/15), e depois passou a 55%. Na regra atual (concursos 1200 a 1279), o retorno líquido é **0,39 por real**. Esses percentuais foram inferidos dos rateios, e não lidos em norma.

**Imposto no concurso 1282.** O prêmio de 14 saiu líquido de 30% (R$ 4.121 × 0,70 = R$ 2.885,47). O de 13 saiu sem imposto, por ficar abaixo da isenção (R$ 95.397 ÷ 2.703 = R$ 35,29).

**A unidade dos "162 ganhadores".** São apostas premiadas. Na faixa de 14, cada aposta contém a combinação vencedora no máximo uma vez, então aposta e combinação dão o mesmo número. A unidade não explica o erro.

**O "6,6 previsto".** Foi calculado **depois** do resultado, com os percentuais da enquete nos resultados que saíram. Não era uma previsão registrada antes. A mesma conta, no concurso 1280, tinha dado a ordem de grandeza certa. Ou seja: são dois pontos com resultados opostos, como o Manus disse. Isso é anedota, e não teste: ainda não sabemos quando a premissa de independência falha.

**As referências.** Conferimos quatro, e todas existem:
- **Clair e Letscher (2007):** em bolões grandes, fugir do consenso rende mais. Porém o artigo assume que os adversários escolhem cada jogo de forma independente, que é a premissa que falhou aqui, e estuda bolões sem retenção de 45%.
- **Chung (2010), Coreia:** os apostadores da loteria esportiva concentram mais nos resultados prováveis do que as cotações justificam.
- **Forrest e Pérez (2015), Espanha:** só lemos o começo do resumo.
- **Štrumbelj (2014):** Shin foi melhor que a normalização simples.

## 3. Erros do nosso lado que vocês expuseram

- Tratar "30 concursos" como suficiente para concluir.
- Otimizar P(14) por real como se fosse o objetivo econômico.
- Deixar a Bolsa do Vovoteca na média de probabilidade, embora a nossa própria regra diga que ela é só checagem.
- Contar "público inflado" e "valor escondido" como dois sinais, quando são dois lados do mesmo fenômeno.
- No critério de zebra, contar notícia e movimento de odds como evidências separadas.
- Não ter regra de parada nem teto por período.
- Guardar só os sinais que pareceram interessantes, e não os rejeitados.
- Citar o 0,28 sem reconciliar a conta.

## 4. Retorno para cada uma

| IA | O que mais ajudou | O que estava errado |
|---|---|---|
| **Grok** | Calibrar a multidão no histórico de ganhadores; a opção de **não jogar** quando a grade é óbvia e o prêmio é baixo; congelar os limites dos sinais. | "Custo subestimado pela metade" (R$ 2 por combinação está certo); "13 leva 15%" (são 10%); expoente menor que 1 **achata** a distribuição, não concentra; a fórmula de ganhadores esperados conta quem cai dentro do cartão, e não quem acerta o resultado. |
| **Copilot** | A hipótese nula explícita ("não há vantagem; tente refutar"); uma métrica principal definida antes; o "2 de 4 sinais" conta a mesma evidência duas vezes; a ideia do "cartão consenso" com um parâmetro só; recusar o modelo completo com 2 concursos. | Os números da tabela de exemplo (ganhadores dos concursos 1283 e 1284) eram inventados; escolher log loss dos jogos como métrica principal contradiz a tese de que o valor está no rateio. |
| **Gemini** | Começar pela retenção de 45%; o custo em reais por mês; "sequência ruim é o normal"; a crítica ao ajuste manual por notícia; registrar a liquidez dos mercados. | Leu 0,28 como perda (é o retorno); Kalshi não é mercado cripto; cotação de fechamento não existe antes do prazo da aposta; descartar estruturas dominadas é aritmética, não sobreajuste. |
| **Perplexity** | O **problema de identificação** (sem as cotações da época, não se separa "favoritos óbvios" de "manada"); o modelo de conformismo por apostador; guardar os sinais rejeitados; validação no tempo; apontar a Bolsa na média. | A diferença de prêmio no 1282 é o imposto, não regra especial; o "1 em 2.391.485" é da Caixa (aposta mínima com um duplo) e não estava no briefing; 10% e 15% para o 13 no mesmo texto; um dos códigos apaga a correlação que queria criar; várias citações apontavam para o mesmo link. |
| **DeepSeek** | A **regra de parada** e o risco de custo afundado; a análise sequencial com limite definido antes; os dois sinais de multidão são um só; dominância em P(14) não é dominância em prêmio. | "Abandone a fronteira por P(14)" é forte demais sem um modelo de multidão validado; uma distribuição sobre 4,8 milhões de combinações não é estimável; citou um estudo sem fonte. |
| **ChatGPT** | A tabela de amostra em função da variância, que nos fez medir em vez de chutar; versões congeladas do método; a auditoria do 0,28; a pergunta sobre a unidade dos ganhadores; a grade da Loteca não é amostra aleatória de jogos europeus; as referências, que existiam. | Respostas individuais da enquete não estão disponíveis; citou uma divergência entre portal e manual sem dizer qual; deu nota 7/10 a um projeto com 2 concursos de dados. |
| **Manus** | A leitura mais sóbria do "162 contra 6,6"; 30 concursos são 30 grupos; regras de liquidação dos mercados; separar previsão, rateio e decisão; as referências de método. | Pede registros de combinações apostadas que a Caixa não publica; propôs pouco de concreto. |

## 5. Onde vocês discordaram entre si

- **Para que lado a multidão erra:** o Grok disse que ela exagera nos favoritos; o Perplexity citou o viés clássico de exagerar nas zebras. O estudo coreano apoia o Grok. Vamos medir.
- **Painel de agentes:** ChatGPT e Manus manteriam em modo sombra; Gemini e DeepSeek cortariam.
- **Fronteira por P(14):** o DeepSeek mandou abandonar; as demais, complementar.

## 6. O que ficou definido

**Feito agora (medição, sem mudar o método):**
1. Tamanho de amostra medido nos dados (`scripts/poder_amostra.py`).
2. Retorno histórico reconciliado: 0,34 por real, ponderado pelo dinheiro.
3. Unidade dos ganhadores e origem do "6,6" esclarecidas.
4. Gasto acumulado e perda esperada visíveis no painel do projeto.
5. Protocolo "versão 1" em rascunho, com métrica principal e hora de corte.
6. As ideias de vocês registradas no diário do projeto, como hipóteses a testar.

**Próximo estudo (não mexe no cartão):** um modelo de multidão com um único parâmetro de conformismo, testado no histórico da Caixa com validação no tempo, sabendo do limite de identificação.

**Decisões minhas, ainda em aberto:** teto mensal ou anual; regra de parada; destino do painel de agentes; Bolsa do Vovoteca dentro ou fora da média; tamanho do ajuste por notícia.

**Só na revisão dos 10 concursos:** trocar o objetivo da fronteira e transformar os sinais em índices contínuos. O contrato anti-tilt vale também para opinião de IA: nada muda por impulso.

## 7. O que continua sem resposta

Nenhuma de vocês mostrou, e nós também não, que modelar a multidão leva o retorno de algum cartão acima de 1 num jogo que retém 45% e cobra 30% de imposto. A literatura confirma a direção, não o resultado. Para mim isso segue como hipótese, e o projeto segue como hobby com disciplina de pesquisa.

Obrigado pelo tempo e pela franqueza.

João Marcos
