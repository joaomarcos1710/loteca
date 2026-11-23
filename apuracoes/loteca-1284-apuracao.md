# Loteca 1284 (especial): apuração

> Apurado em 22/11/2026, noite. Resultados conferidos em placardefutebol, ESPN e ge. **Rateio oficial da Caixa ainda não publicado** (a API devolve vazio para o 1284 às 21h47 BRT): prêmio registrado como 0 e a conferir.

## Resultados

| # | Jogo | Placar | Res. | Mercado (res.) | Multidão (res.) | João | Claude |
|---|---|---|---|---|---|---|---|
| 1 | Palmeiras x Flamengo | 1x1 | X | 25,6% | 42,0% | ❌ (2) | ✅ (1X2) |
| 2 | Athletico-PR x Remo | 4x2 | 1 | 63,7% | 83,4% | ✅ | ✅ |
| 3 | Bahia x Coritiba | 0x1 | 2 | **13,7%** | 4,5% | ✅ (1X2) | ❌ (1) |
| 4 | Atlético-MG x Boca | 0x2 | 2 | 42,5% | 27,3% | ✅ | ✅ |
| 5 | Chapecoense x Cruzeiro | 1x2 | 2 | 65,5% | 79,2% | ✅ | ✅ |
| 6 | Real Madrid x Celta | 2x1 | 1 | 82,2% | 85,4% | ✅ | ✅ |
| 7 | Juventus x Venezia | 4x0 | 1 | 71,8% | 82,0% | ✅ | ✅ |
| 8 | Barcelona x Villarreal | 3x2 | 1 | 80,5% | 84,3% | ✅ | ✅ |
| 9 | Liverpool x Man. United | 4x0 | 1 | 56,2% | 61,8% | ✅ (1X2) | ✅ (1X2) |
| 10 | Fluminense x Mirassol | 1x0 | 1 | 57,3% | 74,3% | ✅ | ✅ |
| 11 | Bragantino x Vasco | 1x0 | 1 | 41,8% | 32,8% | ✅ (1X2) | ✅ (1X2) |
| 12 | Osasuna x Málaga | 1x0 | 1 | 53,1% | 59,7% | ✅ (1X2) | ✅ (1X2) |
| 13 | Atalanta x Inter | 4x4 | X | **20,8%** | 25,6% | ❌ (2) | ❌ (2) |
| 14 | Getafe x Atlético de Madrid | 0x3 | 2 | 61,3% | 72,6% | ✅ | ✅ |

Notas: jogo 1 teve o X no mesmo dia da confirmação do título do Flamengo; jogo 4 foi 0x2 em 90 minutos (final da Sul-Americana, Boca campeão); jogo 13 foi 4x4 com a Inter vencendo por 3x1 aos 57' e o empate saindo de pênalti aos 91'.

## Cartões

| Cartão | Estrutura | Custo | P(14) prevista | P(≥13) | Acertos | Erros | Prêmio |
|---|---|---|---|---|---|---|---|
| João | 5 triplos (3, 4, 9, 11, 12) | R$ 486 | 2,18% | 12,9% | **12** | jogos 1 e 13 | R$ 0 (a conferir) |
| Claude | 5 triplos (1, 4, 9, 11, 12) | R$ 486 | 2,80% | 15,4% | **12** | jogos 3 e 13 | R$ 0 (a conferir) |

Os dois cartões eram iguais em 12 dos 14 jogos. A única diferença foi o triplo (João no 3, Claude no 1): errou o jogo em que o seco estava; o X do jogo 1 e o 2 do jogo 3 saíram. Os dois caíram no jogo 13 (Inter seca, deu X).

## Disputa (regra combinada em 14/11)

1. **Duelo:** 12 x 12 acertos, mesmo custo (R$ 486): **empate, ½ ponto cada**.
2. **Eficiência (P(14) prevista ÷ custo):** Claude 2,80% contra João 2,18%: **ponto para o Claude**.
3. **Caixa:** prêmio − custo: −R$ 486 para cada, a confirmar com o rateio oficial.
4. **Vovô (bolão oficial) e Bancada:** não registrados neste concurso. Os cartões do 1284 dos dois nunca foram lidos (imagens `1284-bolao-vovoteca.png`, `1284-matriz.png`, `1284-bancada*.png`). O Vovô entraria como 3º jogador; sem os cartões não dá para pontuar. **Pendente.**

## Calibração (14 jogos)

| | log loss | Brier |
|---|---|---|
| Mercado (consenso de 20/11) | **0,752** | 0,419 |
| Multidão (VovoEnquete, 1.822 votos) | **0,736** | 0,391 |
| Taxas-base 45/26/29 | 1,002 | 0,600 |

- **A multidão ganhou do mercado neste concurso** (como no 1283; no 1282 foi o contrário). Placar parcial: mercado 1, multidão 2.
- O favorito do mercado ganhou **11 de 14** (esperado 8,5). Os três que falharam: jogo 1 (51,7% no favorito), jogo 3 (66,5%) e jogo 13 (60,6%).
- Os dois resultados mais improváveis foram o jogo 3 (Coritiba 13,7%) e o jogo 13 (X, 20,8%). Os dois derrubaram a maior parte dos cartões.
- Amostra: 3 concursos apurados (1282–1284), 42 jogos. Nada disso é conclusão (mínimo de 30 concursos, protocolo v1).

## O que aprender (registrado, sem mudar o método por um concurso)

1. **Checklist de escalação e rotação de todos os jogos brasileiros na manhã do prazo**, seguido de última coleta de odds. Não foi feito para os jogos de sábado (2, 3 e 5); o jogo 3 (Bahia) foi justamente o que derrubou o meu cartão.
2. **Gravar a cotação de fechamento** de cada jogo, para auditar se o mercado já tinha precificado a escalação.
3. **O triplo foi para o lugar certo?** O triplo no jogo 1 (Claude) acertou o X; o triplo no 3 (João) acertou o 2. Nenhum dos dois cartões decidiu o resultado com o triplo no jogo 13, que era par-moeda (1 x X) e acabou X.
4. Mercado e multidão erraram os mesmos jogos (1, 3, 13). Nenhum sinal de rateio (público inflado ou valor escondido) foi testado ainda neste concurso: sem rateio oficial, o teste fica para quando os ganhadores saírem.

## Pendente

- Rateio oficial da Caixa (14 e 13 acertos, valores) e conferência do prêmio: re-rodar `curl .../api/loteca/1284` e atualizar `dados/cartoes.csv`.
- Previsão de ganhadores (VovoPrevisões, 12h10 de 22/11): 189 apostas com 14 e 8.015 com 13, projetadas com 7 jogos fechados. Comparar com o oficial (métrica 2 do protocolo v1).
- Cartões do Vovô e da Bancada.
