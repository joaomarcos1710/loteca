# Loteca 1282 — apuração

Fonte oficial: API da Caixa (concurso 1282, apurado em 13/11/2026). Os 14 placares conferem com os lançados pelo João no volante.

## Resultados
| Jogo | Placar | Res. | Mercado no resultado | Multidão no resultado |
|---|---|---|---|---|
| 1 Itália x França | 3x1 | 1 | 22,5% | 12,5% |
| 2 Turquia x Bélgica | 1x2 | 2 | 51,5% | 60,0% |
| 3 Albânia x Finlândia | 2x0 | 1 | 51,3% | 43,0% |
| 4 Inglaterra x Croácia | 2x1 | 1 | 77,7% | 81,3% |
| 5 Tchéquia x Espanha | 0x2 | 2 | 81,9% | 81,1% |
| 6 Montenegro x Letônia | 2x1 | 1 | 74,0% | 52,9% |
| 7 Armênia x Chipre | 1x1 | X | 28,4% | 35,0% |
| 8 Moldávia x Cazaquistão | 2x1 | 1 | 35,7% | 39,6% |
| 9 Bulgária x Islândia | 0x5 | 2 | 52,2% | 22,9% |
| 10 Luxemburgo x Estônia | 0x1 | 2 | 25,5% | 26,9% |
| 11 Holanda x Grécia | 7x0 | 1 | 64,9% | 73,7% |
| 12 Sérvia x Alemanha | 1x3 | 2 | 76,8% | 69,4% |
| 13 Escócia x Macedônia | 2x1 | 1 | 81,5% | 80,1% |
| 14 Eslovênia x Suíça | 0x0 | X | 25,6% | 19,5% |

Mercado = consenso de 11/11 14h45 (Polymarket, bet365, Bolsa Vovoteca). Multidão = VovoEnquete, 1.299 votos.

## Rateio oficial
- Arrecadação: R$ 1.734.498,00 (estimativa usada: R$ 1.855.288).
- **14 acertos: 162 ganhadores, R$ 2.885,47 cada.**
- **13 acertos: 2.703 ganhadores, R$ 35,29 cada.**
- Não acumulou. Acumulado para o 1285 (final 5): R$ 206.849,19. Especial: R$ 1.446.211,46. Estimativa do 1283: R$ 500.000.

## Cartões
| Cartão | Estrutura | Custo | P(14) prevista | Acertos | Prêmio |
|---|---|---|---|---|---|
| João | 3T + 3D | R$ 432 | 1,68% | **13** (errou o 14) | **R$ 35,29** |
| Claude | 5T | R$ 486 | 2,99% | 12 (errou o 1 e o 14) | — |

- O triplo do João no jogo 1 pegou a vitória da Itália (22,5% no mercado). Foi decidido depois da notícia do Mbappé (11/11) e do movimento do Polymarket, e é o que separa 13 de 12 entre os dois cartões.
- O jogo 14 (0x0, empate com 25,6%) derrubou os dois cartões, ambos secos na Suíça.
- Os pontos fracos registrados antes dos jogos (jogo 2 seco, jogo 8 sem o Cazaquistão, jogo 10 sem Luxemburgo) não custaram nada.
- **Resultado financeiro do João:** R$ 35,29 de volta sobre R$ 432 apostados (−R$ 396,71).

## Calibração (14 jogos)
| Previsão | Log loss | Brier |
|---|---|---|
| Mercado (consenso) | **0,725** | **0,408** |
| Multidão (VovoEnquete) | 0,842 | 0,494 |
| Taxas-base 45/26/29 | 1,034 | 0,623 |

- O favorito do mercado venceu 10 de 14 (o mercado esperava 8,4). Grade de favoritos que se confirmou.
- Empates: 2 observados, 3,1 esperados.
- O mercado bateu a multidão nos dois concursos apurados (1281 e 1282). Ainda são 2 concursos; o mínimo para concluir é 30.

## Projeção de rateio × real
- Projeção por independência com a enquete (sem ajuste): **6,6 ganhadores de 14** e **166 de 13**. Real: **162** e **2.703**. Erro de 25x no 14 e 16x no 13.
- No 1281 a mesma conta (sem ajuste) acertou a ordem de grandeza (0,7 previsto, 1 real). O fator de correção não é constante: numa grade em que os favoritos ganham, as apostas são muito correlacionadas (bolões e cartões repetem os mesmos favoritos), e a independência subestima muito.
- Conclusão provisória: o "×6" fixo não serve. O ajuste precisa depender de quão "favorita" é a combinação que saiu. Só reavaliar com mais concursos (contrato anti-tilt).

## Aprendizados
1. Notícia posterior às odds, confirmada e com o mercado reagindo (Mbappé, jogo 1), foi o sinal que mais valeu no concurso. Manter a regra de coletar odds de novo na véspera.
2. Polymarket (via API pública) funcionou como fonte de mercado fresca e com regra de 90 minutos. Manter como fonte.
3. Grade fácil: 162 acertadores de 14 pagaram só R$ 2.885. P(14) alto não significa prêmio alto, como o projeto já registrava.
4. Não mudar o método por um concurso.
