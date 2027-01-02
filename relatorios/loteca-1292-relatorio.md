# Loteca 1292 — relatório preliminar (coleta de 01/01/2027)

## A. Resumo
- Jogos: terça 05/01 e quarta 06/01. **Prazo: terça 05/01 às 15h** (Caixa; o Vovoteca diz 15h30, confirmar no app). Prêmio estimado R$ 600 mil.
- **Preliminar:** sem desfalques, sem casas e sem enquete. Refazer na segunda 04/01.

## B. Os 14 jogos (probabilidades em %, estimativa de mercado)
| # | Jogo | Quando | 1 | X | 2 | Classificação | Palpite |
|---|---|---|---|---|---|---|---|
| 1 | Lazio x Inter de Milão | qua 06/01 · 16h45 | 36.6 | 25.7 | 37.7 | alta incerteza | 12 |
| 2 | Nottingham Forest x Hull City | ter 05/01 · 16h30 | 60.9 | 23.2 | 15.9 | favorito forte | 1 |
| 3 | Sunderland x Liverpool | ter 05/01 · 17h15 | 18.6 | 22.9 | 58.5 | favorito vulnerável | 2 |
| 4 | Arsenal x Brentford | ter 05/01 · 16h30 | 62.7 | 21.3 | 16.0 | favorito forte | 1 |
| 5 | Brighton x Bournemouth | ter 05/01 · 16h30 | 56.9 | 22.3 | 20.8 | favorito vulnerável | 1 |
| 6 | Everton x Aston Villa | ter 05/01 · 16h30 | 31.8 | 26.7 | 41.5 | jogo equilibrado | 1X2 |
| 7 | Milan x Fiorentina | ter 05/01 · 16h45 | 55.1 | 23.3 | 21.6 | favorito vulnerável | 1 |
| 8 | Juventus x Torino | qua 06/01 · 8h30 | 65.3 | 21.0 | 13.8 | favorito forte | 1 |
| 9 | Lecce x Parma | qua 06/01 · 11h | 47.2 | 28.7 | 24.0 | jogo equilibrado | 1 |
| 10 | Frosinone x Bologna | qua 06/01 · 11h | 40.5 | 24.8 | 34.8 | jogo equilibrado | 12 |
| 11 | Atalanta x Como | qua 06/01 · 14h | 30.3 | 24.8 | 44.9 | jogo equilibrado | 12 |
| 12 | Crystal Palace x Chelsea | qua 06/01 · 16h30 | 21.7 | 24.2 | 54.1 | favorito vulnerável | 2 |
| 13 | Fulham x Tottenham | qua 06/01 · 16h30 | 27.8 | 26.8 | 45.4 | jogo equilibrado | 1X2 |
| 14 | Leeds United x Manchester City | qua 06/01 · 17h15 | 29.3 | 25.8 | 44.9 | jogo equilibrado | 12 |

## C. Zebras
Nenhuma com evidência (exige 2 de 4 sinais; as notícias ainda não foram coletadas).

## D. Jogos que mais pedem cobertura
13 (Fulham x Tottenham), 6 (Everton x Aston Villa), 1 (Lazio x Inter), 10, 11 e 14.

## E. Estruturas (fronteira, cartão por maximin)
| Estrutura | Custo | P(14) | 1 em | Pior cenário |
|---|---|---|---|---|
| 1D+3T | R$ 108 | 0,179% | 558 | 0,096% |
| 3D+2T | R$ 144 | 0,223% | 449 | 0,128% |
| **4D+2T** | **R$ 288** | **0,364%** | **274** | 0,226% |
| 5T | R$ 486 | 0,530% | 189 | 0,308% |

## F. Cartão padrão
**4D+2T (R$ 288)**, coluna "Palpite" da tabela B. Vale só se o João não escolher outro até o corte.

## G. Coberturas
Triplos em 6 e 13; duplos em 1, 10, 11 e 14, os jogos em que o favorito tem menos de 46%.

## H. Fontes e limitações
- [Programação da Caixa](https://loterias.caixa.gov.br/Paginas/Programacao-Loteca.aspx) e [post do Vovoteca](https://vovoteca.com/2026/12/31/loteca-1292analises-prognosticos-matriz-boloes-oficiais/).
- Kalshi 01/01 22h36 BRT (`dados/odds/`), Polymarket ~22h40 (jogos 1, 2, 3, 4, 6, 7, 14), Bolsa Vovoteca 01/01.
- Polymarket e parte do Kalshi com pouco volume. Única divergência >= 3 p.p.: jogo 6 (Bolsa x demais).
- Jogos supostos independentes. Nada aqui é promessa de ganho.

**Decisão do João (02/01):** teto de R$ 288 (4D+2T). As marcas podem mudar na recoleta de segunda.
