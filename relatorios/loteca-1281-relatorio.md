# ⚠️ Loteca 1281: relatório, versão 2 (06/11/2026, madrugada)

**A versão 1, logo abaixo, está SUPERADA** nas seções B, D, E e F. Naquela versão, a base vinha de uma fonte por jogo; agora é a **média de 4 fontes** (Kalshi, SportyTrader/SportPesa, bet365 e Bolsa Vovoteca). O otimizador também passou a escolher o cartão por **maximin**, como manda o método. Os números abaixo vêm de `scripts/loteca_1281.py` e de `scripts/fronteira.py 1281`.

## Probabilidades atuais (média das fontes, sem margem) e multidão (VovoEnquete 980 + Guia 156)
| # | Jogo | 1 | X | 2 | Multidão 1/X/2 |
|---|---|---|---|---|---|
| 1 | Atlético de Madrid x Barcelona | 25.4 | 21.9 | 52.7 | 19/23/58 |
| 2 | Brighton x Brentford | 50.1 | 24.4 | 25.5 | 62/28/10 |
| 3 | Crystal Palace x Liverpool | 17.6 | 21.8 | 60.6 | 17/20/62 |
| 4 | Sunderland x Chelsea | 25.7 | 25.9 | 48.4 | 13/17/70 |
| 5 | Genoa x Milan | 20.1 | 26.3 | 53.6 | 17/24/59 |
| 6 | Monza x Atalanta | 28.1 | 25.0 | 46.9 | 19/32/49 |
| 7 | Real Sociedad x Rayo Vallecano | 57.8 | 22.3 | 19.9 | 76/18/6 |
| 8 | Manchester United x Aston Villa | 44.3 | 25.4 | 30.3 | 56/25/19 |
| 9 | Vasco x Palmeiras | 37.1 | 27.9 | 35.1 | 27/30/44 |
| 10 | Inter x Como | 51.2 | 22.6 | 26.1 | 47/27/26 |
| 11 | Brest x Lyon | 33.8 | 27.1 | 39.2 | 19/31/50 |
| 12 | Ceará x América-MG | 57.6 | 24.4 | 18.0 | 74/19/8 |
| 13 | Goiás x Ponte Preta | 86.7 | 9.9 | 3.5 | 84/12/4 |
| 14 | Fiorentina x Juventus | 26.9 | 26.6 | 46.5 | 21/33/46 |

## Fronteira até R$ 600 (sem as dominadas; a estrutura será decidida junto com o João perto do fechamento)
| Estrutura | Custo | P(14) | 1 em | Pior cenário | P(≥13) | Cartão (maximin) |
|---|---|---|---|---|---|---|
| 0D3T | R$ 54 | 0.127% | 786 | 0.063% | 1.33% | 9T 11T 14T |
| 5D0T | R$ 64 | 0.132% | 755 | 0.072% | 1.30% | 6D 8D 9D 11D 14D |
| 2D2T | R$ 72 | 0.149% | 669 | 0.081% | 1.49% | 6D 9T 11T 14D |
| 4D1T | R$ 96 | 0.184% | 545 | 0.099% | 1.74% | 6D 8D 9T 11D 14D |
| 1D3T | R$ 108 | 0.204% | 491 | 0.110% | 1.96% | 6D 9T 11T 14T |
| 3D2T | R$ 144 | 0.252% | 397 | 0.135% | 2.29% | 6D 8D 9T 11T 14D |
| 0D4T | R$ 162 | 0.271% | 368 | 0.146% | 2.53% | 6T 9T 11T 14T |
| 5D1T | R$ 192 | 0.274% | 365 | 0.161% | 2.40% | 4T 6D 8D 9D 11D 14D |
| 2D3T | R$ 216 | 0.343% | 291 | 0.184% | 2.99% | 6D 8D 9T 11T 14T |
| 4D2T | R$ 288 | 0.379% | 264 | 0.222% | 3.18% | 4T 6D 8D 9T 11D 14D |
| 1D4T | R$ 324 | 0.460% | 217 | 0.247% | 3.86% | 6D 8T 9T 11T 14T |
| 3D3T | R$ 432 | 0.520% | 192 | 0.303% | 4.17% | 4T 6D 8D 9T 11T 14D |
| 0D5T | R$ 486 | 0.613% | 163 | 0.330% | 4.94% | 6T 8T 9T 11T 14T |

Dominadas (há opção mais barata com P(14) maior): 6D0T, 7D0T, 6D1T, 8D0T, 5D2T

**Correções desta versão:**
- A antiga "checagem com o Kalshi" era circular, porque o Kalshi já entra na média. Agora cada fonte é comparada com a média das outras: **nenhuma se afasta 3 p.p. ou mais em nenhum jogo**.
- O horário do Kalshi é **19h21 de Brasília** (22h21 UTC). As notícias de Rodri, Saldivia e do Liverpool saíram antes desse horário e seguem precificadas (AJ = 0).
- A afirmação "favoritos fortes são subestimados" foi retirada (ver `metodologia/estudos-2026-11-05.md`).
- As seções do Professor e do Advogado do Azarão estão em `radares/loteca-1281-professor.md` e no volante.

---

# Loteca 1281 — Relatório pré-concurso

**Versão 1:** 05/11/2026, por volta de 19h (horário de Brasília). As odds são de 05/11, entre 12h e 18h30 (Brasília).
**Script:** `scripts/loteca_1281.py`. **Banco:** `dados/jogos.csv`.

## A. Resumo do concurso

| Item | Valor | Status |
|---|---|---|
| Concurso | 1281 | confirmado (Caixa) |
| Jogos | 14, todos no domingo 08/11/2026 | confirmado (Caixa) |
| **Prazo** | **até 10h de domingo, 08/11** | confirmado (página de programação da Caixa) |
| Primeiro jogo | 11h (Brighton, Palace, Sunderland, Genoa, Monza) | Kalshi / Oddspedia |
| Último jogo | 19h15 (Ceará x América-MG; Goiás x Ponte Preta) | Série B, 37ª rodada |
| Prêmio estimado | a página inicial da Caixa mostra R$ 1.000.000,00 | **não confirmei** que se refere ao 1281 |
| Preço | R$ 2,00 por combinação | tabela de preços da Caixa |

**Riscos específicos deste concurso:**
- ✅ **Atualização 05/11 19h:** o adiamento na LaLiga foi **descartado**. A rodada da 1ª divisão está mantida, e nenhum jogo adiado está na grade (El Mundo, 05/11 18h32 CET: https://www.elmundo.es/deportes/2026/11/05/6aeca23821efa0862d8b45a5.html). Mantenho o item abaixo só como registro.
- **Possível adiamento na LaLiga (jogos 1 e 7).** A AFE pediu a suspensão da rodada após a morte de Jesús de Miguel, jogador do Tenerife.
  - A rádio COPE (05/11) informa que LaLiga e RFEF decidiram manter a rodada. É uma reportagem, **ainda sem comunicado oficial**.
  - Pela regra da Caixa, um jogo adiado tem o resultado **definido por sorteio**. Não sei como o sorteio pesa os três resultados. Antes de apostar, conferir se saiu comunicado oficial.
- **Jogo 9 é mata-mata (volta da semifinal da Copa do Brasil).** O Palmeiras venceu a ida por 1x0 e na Loteca valem os 90 minutos. O empate classifica o Palmeiras, então o Vasco precisa sair para o jogo.

## B. Os 14 jogos

Probabilidades sem a margem das casas (método de Shin). **Nenhum ajuste por notícia foi aplicado** (motivo no item G).

Siglas de risco: **mm** = jogo de meio de semana (rotação); **adi** = risco de adiamento.

| # | Jogo | Odds 1/X/2 | p1 | pX | p2 | Kalshi (checagem) | Classificação | Risco | Palpite seco | Observação |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Atlético x Barcelona | 3.70/4.19/1.83 | 25,3 | 22,2 | 52,5 | 25,5/21,6/52,9 | favorito vulnerável | adi | 2 | Barça sem Rodri, Olmo, Espart e Bardghji; Koundé e Christensen em dúvida. Atlético sem Koke e Cuti Romero (fonte única) |
| 2 | Brighton x Brentford | 1.91/3.86/3.69 | 50,3 | 24,2 | 25,4 | 49,0/25,5/25,5 | favorito vulnerável · **par-moeda** | mm | 1 | Brighton tem Conference na semana |
| 3 | Crystal Palace x Liverpool | 5.10/4.34/1.59 | 18,0 | 21,4 | 60,7 | 16,7/22,5/60,8 | favorito forte | mm | 2 | Mateta suspenso (confirmado). Palace jogou Europa League na quinta. Liverpool perdeu na quarta; Gravenberch em dúvida |
| 4 | Sunderland x Chelsea | 3.59/3.63/2.00 | 26,2 | 25,8 | 48,0 | 26,3/25,3/48,5 | favorito vulnerável · **par-moeda** | — | 2 | Chelsea sem João Pedro, Reece James e Lacroix; Hato em dúvida |
| 5 | Genoa x Milan | 4.59/3.58/1.80 | 20,2 | 26,3 | 53,5 | 19,8/26,7/53,5 | favorito vulnerável | mm | 2 | Milan jogou Europa League na quinta; tem 5 desfalques confirmados |
| 6 | Monza x Atalanta | 3.33/3.78/2.04 | 28,3 | 24,7 | 47,0 | 28,7/24,8/46,5 | jogo equilibrado | — | 2 | Atalanta com cerca de 10 desfalques (Sky). Oddspedia mostra 38/26/36 e destoa: tratado como erro |
| 7 | Real Sociedad x Rayo | 1.66/4.18/4.66 | 58,0 | 22,2 | 19,8 | 56,9/22,5/20,6 | favorito forte | mm, adi | 1 | Real Sociedad empatou 1x1 com o Lyon na quinta |
| 8 | Man United x Aston Villa | 2.22/3.65/3.15 | 43,5 | 26,1 | 30,4 | — | jogo equilibrado | mm | 1 | Os dois jogaram a Champions na terça. United em 17º. Lista de desfalques contraditória |
| 9 | Vasco x Palmeiras | 2.44/3.15/2.55 | 36,9 | 27,9 | 35,2 | — | **alta incerteza** | mm | 1 | Copa do Brasil (ida: Palmeiras 1x0). Vasco venceu o Athletico por 3x1 na quarta |
| 10 | Inter x Como | 1.89/4.10/3.75 | 51,4 | 23,2 | 25,4 | — | favorito vulnerável | — | 1 | Lautaro fora (confirmado, Gazzetta 05/11). Stones e Jones voltam. Como é o 4º colocado |
| 11 | Brest x Lyon | 2.90/3.55/2.44 | 33,3 | 27,0 | 39,7 | — | jogo equilibrado | mm | 2 | Lyon jogou Europa League na quinta |
| 12 | Ceará x América-MG | 1.63/3.60/4.50 | 56,9 | 24,2 | 18,9 | — | favorito forte | — | 1 | Ceará precisa de 1 ponto para escapar; América-MG já rebaixado |
| 13 | Goiás x Ponte Preta | 1.10/7.20/15.00 | 85,6 | 10,5 | 3,9 | — | favorito forte | — | 1 | Goiás briga pelo G6; Ponte é lanterna. Lucas Rodrigues (Goiás) suspenso |
| 14 | Fiorentina x Juventus | 3.50/3.55/2.12 | 27,3 | 26,9 | 45,7 | — | jogo equilibrado · **par-moeda** | mm | 2 | Juve jogou Europa League na quinta. Fiorentina sem vitória em casa na temporada |

- **Margem média das odds:** 6,3%.
- **Concordância com o Kalshi (jogos 1–7):** diferença de no máximo 1,3 p.p.
  - Não são fontes independentes: as duas são "mercado".

## C. Ranking de zebras

**Nenhuma zebra passa no critério.** A regra exige pelo menos 2 de 4 sinais:
1. divergência de 3 p.p. ou mais em relação ao mercado;
2. notícia confirmada, publicada depois das cotas, que enfraqueça o favorito;
3. contexto estrutural medido;
4. movimento de odds.

Neste concurso:
- **Sinal 1:** não ocorre. O Kalshi confirma o mercado.
- **Sinal 2:** as notícias confirmadas são do mesmo dia das cotas ou anteriores, então já estão no preço.
- **Sinal 4:** ainda não há série de odds.

**Em observação** (não são zebras, são jogos para reavaliar na véspera):
- **Jogo 9:** a necessidade do Vasco de vencer é contexto estrutural, mas ainda não está medido. Mata-mata tende a ter jogo truncado? Não tenho dado; o banco vai medir com a tag `mata-mata`.
- **Jogos 3 e 5:** favoritos que jogaram no meio da semana. O mercado já desconta isso, e só a escalação de domingo traz informação nova.
- **Jogo 1:** os desfalques do Barça, se Koundé e Christensen forem confirmados fora.

## D. Jogos que mais merecem cobertura

O otimizador escolhe, nesta ordem, os jogos com o favorito mais fraco:

**9 (36,9%)** → **8 (43,5%)** → **11 (39,7%)** → **14 (45,7%)** → **6 (47,0%)** → **4 (48,0%)**

Depois vêm 2 (50,3%), 10 (51,4%) e 1 (52,5%). Esses três ficam **secos** em todas as estratégias. É o maior risco do cartão.

## E. Comparação A × B (e C, ainda não autorizada)

| | A — 6 duplos | B — 5 triplos | C — 2T + 4D *(não oficial)* |
|---|---|---|---|
| Combinações / custo | 64 / R$ 128 | 243 / R$ 486 | 144 / R$ 288 |
| **P(14) base** | 0,198% (1 em 505) | **0,599% (1 em 167)** | 0,376% (1 em 266) |
| P(14) pior cenário | 0,117% | 0,323% | 0,220% |
| P(13 exato) | 1,6% | 4,2% | 2,8% |
| **P(≥13)** | 1,8% | **4,8%** | 3,2% |
| E[nº de combinações com 13] | 0,032 | 0,102 | 0,063 |
| **P(14) por R$ 10 mil** | **0,155** | 0,123 | 0,131 |

**Leitura (estimativa):**
- **A é a mais eficiente por real.** B rende 3× o P(14) de A, mas custa 3,8×.
- **B maximiza a chance absoluta** de 14 e de 13. Lembrando: se ninguém fizer 14, o prêmio vai para quem fez 13.
- **C fica no meio:** tanto no P(14) por real quanto no custo, não há ganho de eficiência sobre A.
- Valor esperado negativo nas três: só 55% da arrecadação volta em prêmios.

## F. Cartões

**Estratégia A — 6 duplos (R$ 128)**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 2 | **12** | 2 | **12** | 1 | **12** | **12** | 1 | **12** | 1 | 1 | **12** |

**Estratégia B — 5 triplos (R$ 486)**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 2 | 2 | 2 | **1X2** | 1 | **1X2** | **1X2** | 1 | **1X2** | 1 | 1 | **1X2** |

**Estratégia C — 2 triplos + 4 duplos (R$ 288), só se você autorizar**

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 1 | 2 | **12** | 2 | **12** | 1 | **12** | **1X2** | 1 | **1X2** | 1 | 1 | **12** |

Na C, a alternativa "11 duplo + 14 triplo" empata em P(14), 0,376%.

## G. Justificativa das coberturas

- **Sem ajustes (AJ vazio).** Nenhuma notícia é ao mesmo tempo confirmada **e** posterior às cotas.
  - O Mateta está suspenso desde 01/11 e o Lautaro está fora desde antes de 05/11: o mercado já precificou.
  - Rotação de quem jogou na quinta é antecipada pelo mercado.
  - Ajustar agora seria contar a mesma informação duas vezes.
- **Duplos "12", sem o empate, nos jogos 6, 8, 9 e 11.** No 6, no 8 e no 11, o 2º resultado mais provável supera o empate. No 9, a diferença é de 7 p.p. (35,2 contra 27,9). Pela regra, cobre-se os dois mais prováveis.
- **⚠️ Jogos 4 e 14 são par-moeda:** o empate está a 0,4 p.p. do mandante. Pela regra do projeto, o par **não** deve ser decidido pelo modelo, e sim por:
  - evidência (escalação, "tendência de empate" do Vovoteca); ou
  - menor concentração da multidão: o radar diário do Vovoteca vai medir isso nos comentários.
  - Hoje está "12" por padrão. **Decidir até sábado à noite.** Primeiro sinal, de 05/11: a Bolsa do Vovoteca inverte a ordem e põe o X à frente do 1 nos dois jogos (4: X 27 x 1 25; 14: X 27 x 1 26), e o Vovô vê tendência de empate no 4. É uma diferença do tamanho de ruído e não é fonte independente. Trocar para "2X" muda P(14) em menos de 1%, mas pode reduzir a divisão do prêmio se a multidão estiver no "12".
- **Jogo 2 também é par-moeda**, mas fica seco: não afeta o cartão.
- **No jogo 9 o triplo é natural (B e C):** é o jogo de três vias mais aberto do concurso.

## H. Fontes e limitações

**Odds:**
- **SportyTrader** (média de 13 casas), jogos 1–7, por exemplo:
  - https://www.sportytrader.com/en/odds/atletico-madrid-barcelona-8586524/
  - https://www.sportytrader.com/en/odds/genoa-ac-milan-8522195/
  - https://www.sportytrader.com/en/odds/monza-atalanta-8522197/
  - https://www.sportytrader.com/en/odds/real-sociedad-rayo-vallecano-8586530/
  - Jogos 1–4 vieram do índice de busca do Firecrawl em 05/11: o horário exato da captura é desconhecido.
- **SportPesa** (casa única), jogos 8–14:
  - https://www.ke.sportpesa.com/en/sports-betting/football-1/ (Premier, Copa do Brasil, Serie A, Ligue 1, Série B)
  - Consulta em 05/11, por volta das 13h (Brasília).
- **Kalshi** (mercado de previsão), checagem dos jogos 1–7, por exemplo:
  - https://kalshi.com/markets/kxlaligagame/atletico-vs-barcelona/kxlaligagame-26nov08atmbar
  - Consulta em 05/11, entre 17h49 e 18h33 (Brasília).
- **Oddspedia** (melhores odds de 4 casas dos EUA), checagem dos jogos 8–14. A margem aparece subestimada.

**Notícias:**
- Barça: Sports Mole (05/11), https://www.sportsmole.co.uk/football/barcelona/injury-news/injuries-and-suspensions/rodri-olmo-kounde-garcia-espart-updates-barcelona-injury-suspension-list-vs-atletico_608460.html
- Adiamento na LaLiga:
  - COPE (05/11), https://www.cope.es/programas/el-partidazo-de-cope/audios/intencion-disputen-todos-partidos-laliga-salvo-aplazados-20261105_3468892.html
  - SI (04/11), https://www.si.com/soccer/why-atletico-madrid-vs-barcelona-risk-suspension-11-26
- Mateta suspenso: Sports Mole (01/11), https://www.sportsmole.co.uk/football/liverpool/news/a-13-minute-disaster-var-call-that-has-derailed-palaces-liverpool-plans_608170.html
- Chelsea: Sports Mole (05/11), https://www.sportsmole.co.uk/football/chelsea/injury-news/injuries-and-suspensions/martinez-pedro-hato-latest-chelsea-injury-suspension-list-vs-sunderland_608400.html
- Desfalques da 11ª rodada da Serie A: Sky Sport (03/11), https://sport.sky.it/calcio/serie-a/2026/11/03/serie-a-indisponibili-infortunati-squalificati-giornata-11
- Lautaro, Stones e Jones (Inter): Gazzetta (05/11), https://www.gazzetta.it/en/football/fantanews/05-11-2026/inter-chivu-welcomes-back-stones-and-jones-against-como-lautaro-back-after-break.shtml
- Vasco:
  - ida da Copa do Brasil: ge (01/11), https://ge.globo.com/sp/futebol/copa-do-brasil/jogo/01-11-2026/palmeiras-vasco.ghtml
  - Athletico 1x3 Vasco: ge (04/11), https://ge.globo.com/pr/futebol/brasileirao-serie-a/jogo/04-11-2026/atletico-pr-vasco.ghtml
- Lucas Rodrigues (Goiás) suspenso: ge (04/11), https://ge.globo.com/go/futebol/times/goias/noticia/2026/11/04/goias-tem-o-desfalque-de-lucas-rodrigues-suspenso-contra-a-ponte-preta.ghtml
- Situação do Ceará: Noticio (02/11), https://noticio.com.br/noticia/152/ceara-leva-virada-do-athletic-e-precisa-de-um-ponto-para-escapar-do-rebaixamento-na-serie-b-entenda-a-conta
- Regra de jogo adiado (resultado por sorteio): https://loterias.caixa.gov.br/Paginas/loteca.aspx

**Limitações:**
- **Duas bases de odds diferentes:** média de 13 casas nos jogos 1–7 e casa única nos jogos 8–14. A margem e o viés podem diferir entre os dois blocos.
- **Sem movimento de odds:** não há leitura de abertura contra atual. Coletar de novo no sábado, depois das coletivas e dos relacionados.
- **Desfalques de Man United, Juventus e Fiorentina** vêm de prévias (footballpredictions, LiveScore) com listas contraditórias. Não usados.
- **Sem dados:**
  - desfalques de Sunderland, Brentford (só lista antiga), Ceará, América-MG e Ponte Preta;
  - escalação do Vasco na quarta;
  - resultado de Palmeiras x Remo (05/11).
- **Ainda não publicado:** as cotas "Bolsa" e a tendência de empate do Vovoteca para o 1281. O radar diário vai buscar.
- **Premissa de independência:** os jogos 12 e 13 são da mesma rodada da Série B, e os jogos europeus da mesma rodada podem ter correlação leve. Efeito provavelmente pequeno, não medido.
- **Calibração:** o modelo é o próprio mercado. Não há validação histórica (0 de 30 concursos).

## Pendências até o prazo (domingo, 10h)

1. **Você:** escolher a estratégia (A, B ou C; a C só se autorizada).
2. Decidir o par-moeda dos jogos 4 e 14, com o termômetro da multidão do radar do Vovoteca.
3. Sábado à noite: coletar as odds de novo, ver as coletivas e as notícias de Koundé/Christensen e Gravenberch, e checar o comunicado da LaLiga sobre adiamento.
4. Depois da aposta: `cartoes/loteca-1281-cartao-apostado.md` e `banco.registrar_cartao(...)`.
