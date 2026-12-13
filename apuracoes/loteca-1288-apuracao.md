# Apuração Loteca 1288 (MS, 08–09/12/2026)

Resultados conferidos em 4+ fontes (BBC, ESPN, CBS, DFB, FIFA, AS, clubes). Tempo regulamentar.

| # | Jogo | Placar | Res. | Mercado (consenso) | Multidão (enquete parcial) |
|---|---|---|---|---|---|
| 1 | Palmeiras x Toluca | 2–1 | 1 | 43,8% | 72% |
| 2 | Viking x Feyenoord | 3–2 | 1 | 42,8% | 34% |
| 3 | Roma x Sporting | 0–0 | X | 19,7% | 18% |
| 4 | Aston Villa x PSG | 1–1 | X | 23,5% | 15% |
| 5 | Barcelona x Man City | 2–1 | 1 | 48,7% | 77% |
| 6 | Bayern x Slavia | 3–5 | 2 | **5,5%** | 3% |
| 7 | Man Utd x Leipzig | 1–1 | X | 22,2% | 29% |
| 8 | Napoli x Brugge | 2–1 | 1 | 53,3% | 72% |
| 9 | Betis x Como | 0–0 | X | 24,7% | 31% |
| 10 | Arsenal x Real Madrid | 2–4 | 2 | 33,4% | 26% |
| 11 | Dortmund x Inter | 2–1 | 1 | 38,3% | 45% |
| 12 | LASK x Fenerbahçe | 2–2 | X | 25,5% | 33% |
| 13 | Liverpool x Porto | 1–2 | 2 | 15,3% | 5% |
| 14 | PSV x Atlético | 1–1 | X | 22,6% | 27% |

Rodada dura, a segunda seguida: **6 empates** (3, 4, 7, 9, 12, 14; o 1287 também teve 6), 2 zebras do tipo "surpresa/zebra" (Bayern 5,5% e Liverpool 15,3% caíram em casa) e **só 5 dos 14 favoritos do mercado acertaram** (1, 2, 5, 8, 11). Chance de 6+ empates em 14 jogos com ~24% cada: ≈ 9%. Duas rodadas seguidas assim: ≈ 1%.

## Cartões
| Cartão | Estrutura | Custo | P(14) prev. | Acertos | Prêmio |
|---|---|---|---|---|---|
| Claude | 6D (1,2,9,10,11,12) | R$ 128 (teórico) | 0,196% | **6** | 0 |
| João (7D escolhido pelo Claude; **não apostado**, prazo vencido) | 7D (1,2,5,9,10,11,12) | R$ 256 (teórico) | 0,316% | **6** | 0 |
| Vovô, bolão A (7D+1T) | 7D+1T | R$ 768 | 0,196% | **10** | 0 |

Erros do Claude/João: 3 (Roma 0–0), 4 (PSG 1–1), 6 (Slavia), 7 (Leipzig 1–1), 9 (Betis 0–0), 12 (LASK 2–2), 13 (Porto), 14 (PSV 1–1). Os duplos 9 e 12 eram 1/2 pela regra do par (X em 3º, a 14 e 15 p.p. do 2º): **a regra foi aplicada corretamente**; o X é que veio.
O bolão do Vovô errou 6, 10, 13 e 14. Cobrir o X nos jogos 3, 4, 7, 9 e 12 rendeu 4 acertos a mais que os nossos.

Ninguém dos nossos chegou a 13: sem prêmio. Rateio oficial da Caixa ainda não conferido (acumulou ou não: atualizar).

## Disputa (3 jogadores)
- **Duelo:** Vovô 10, Claude 6, João-teórico 6 → ponto do Vovô.
- **Eficiência (P14 ÷ custo):** Claude 1,53e-5, João 1,23e-5, Vovô 0,26e-5 → ponto do Claude. O cartão do João não foi apostado e vale só como referência; o placar sai igual com ou sem ele.
- **Caixa:** João R$ 0 (não apostou), Claude −R$ 128 (teórico), Vovô −R$ 768.

## Calibração
Log loss do consenso 1,335 contra multidão 1,363 (enquete parcial) nos 14 jogos. Mercado e multidão errados quase igualmente. Nenhuma conclusão com um concurso (mínimo 30).

## Aprendizados (sem mudar o método)
1. Dois concursos seguidos com 6 empates. Registrar "empates por rodada" e "favoritos acertados" na revisão dos 10 concursos (próxima: 1291). Não trocar de estratégia por isso (contrato anti-tilt).
2. Secos de ~50% (jogos 4, 7, 14) caíram todos. Chance de os 7 secos do cartão passarem juntos era 2,3%, como avisado.
3. **Prazo:** o João só escolheu a estrutura depois do fechamento (13h de terça). Para o 1289 (prazo sábado 11h), decidir na sexta.
4. A zebra do Slavia (5,5%) estava na regra 0–12%, mas sem evidência de 2 sinais; o preço era "loteria", como previsto.


## Rateio oficial (conferido em 13/12/2026)
- Fonte: API oficial da Caixa (campos lidos por busca), Loto Calculada e Terra, publicados em 10/12.
- Arrecadação: **R$ 1.685.832,00** (≈ 842.916 apostas). Ganhadores de 14: **0**. Ganhadores de 13: **0**. O 14 acumulou.
- Acumulado para o 1289: **R$ 1.199.267,77** (era R$ 680.031,50 no 1287; diferença R$ 519.236,27 = 30,8% da arrecadação = 26,95% do 14 + 3,85% do fundo do 13 sem ganhador). Reservas: final 0/5 R$ 310.806,35; especial R$ 310.806,35.
- Estimativa da Caixa para o 1289: R$ 2.000.000.
- Previsão x real: mediana de ganhadores de 14 = 0 (real 0); de 13 = 15 (real 0, no p10 da simulação). Arrecadação real 23% abaixo do ponto central da premissa (R$ 2,2 mi).
