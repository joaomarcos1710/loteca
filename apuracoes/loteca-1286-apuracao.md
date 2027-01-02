# Loteca 1286 MS — apuração (03/12/2026)

## Rateio oficial (portal da Caixa, print do João 03/12 08h37)
| Faixa | Apostas | Prêmio por aposta |
|---|---|---|
| 14 acertos | **1.328** | **R$ 1.842,33** |
| 13 acertos | **19.000** | **R$ 11,18** |

Arrecadação **R$ 3.863.752,00**. Estimativa do 1287: **R$ 600.000**. Acumulado para o 1290 (final 0): R$ 148.754,46; para especial: R$ 148.754,46.

**Conferência da regra (bate ao centavo):** 14 = acumulado do 1285 (R$ 1.405.331,62) + 26,95% da arrecadação = R$ 2.446.612,78 (pago: R$ 2.446.614,24). 13 = 5,5% da arrecadação (R$ 212.506; pago R$ 212.420). Acumulado 1290 = 3,85% da arrecadação. Confirma a regra regular do CLAUDE.md.

## Resultados
`1 2 X 1 1 1 1 X 1 1 1 2 1 1` — Barcelona 2x1 · R. Sociedad 0x4 R. Madrid · Brentford 1x1 Arsenal · Newcastle 2x1 United · Chelsea 2x1 Palace · Liverpool 2x1 Sunderland · City 2x0 Leeds · **Athletico 1x1 São Paulo** · Cruzeiro 3x2 Inter · Grêmio 1x0 Mirassol · Bragantino 2x1 Fluminense · Remo 0x3 Corinthians · Santos 4x0 Botafogo · Vasco 3x0 Vitória. Doze favoritos e dois empates.

## Cartões
| Jogador | Estrutura | Custo | P(14) prevista | Acertos | Prêmio | Saldo |
|---|---|---|---|---|---|---|
| João | 4D + 2T | R$ 288 | 0,981% | 13 (erro: 8) | R$ 11,18 | −R$ 276,82 |
| Claude (teórico) | 4T | R$ 162 | 1,045% | 13 (erro: 8) | R$ 11,18 | −R$ 150,82 |
| Vovô (bolão A) | 7D + 1T | R$ 768 | 0,843% | 13 (erro: 8) | R$ 11,18 | −R$ 756,82 |

Os três foram seco no Athletico (67% no mercado); saiu empate (23%). O triplo no jogo 3 (Brentford 1x1 aos 88') salvou o 13 de todos.

## Disputa (regra: 1º leva o ponto; empate em acertos = menor custo)
- **Duelo:** Claude (13, R$ 162). **Eficiência:** Claude (0,65% por R$ 100; João 0,34%; Vovô 0,11%).
- Placar após 1286 (João x Claude x Vovô): **duelo 1,5 x 3,5 x 1; eficiência 1 x 5 x 0.**

## Métrica 2 — previsão de ganhadores (protocolo v1)
| Previsão | 14 | 13 | Erro log 14 | Erro log 13 |
|---|---|---|---|---|
| Gravada antes do corte (01/12 22h) | 36 | 586 | **3,61** | **3,48** |
| Modelo com resultados reais (não vale como previsão) | 786 | 9.811 | 0,52 | 0,66 |
| VovoPrevisão (após os jogos) | 900–1.200 | > 20 mil | 0,23 | −0,05 |

A previsão pré-corte errou por um fator de ~37. Causas: (1) a conta usou a média sobre resultados possíveis, e o dia teve 12 de 14 favoritos, justamente o que a multidão marca; (2) arrecadação subestimada (premissa R$ 2,84 mi; real R$ 3,86 mi, +36%). A previsão pré-corte só é útil com uma faixa larga; um número central não basta. Registrar isso na revisão dos 10 concursos, **sem mudar o método por um concurso**.

## Aprendizados
1. Rodada de favoritos dilui o 14: 1.328 acertadores com R$ 1.842 (abaixo da isenção de IR). Acertar 14 aqui pagaria menos de 7 vezes o custo do cartão do João.
2. O 13 de concurso regular é simbólico (R$ 11,18). Não conta como "quase lucro".
3. Triplo em jogo de três vias (jogo 3) salvou os três cartões; seco em favorito de 67% (jogo 8) derrubou os três.
4. Erro meu na tarde de 02/12: tratei Brentford 0x1 (88') como final. Ler placar como final só com "FT/Final" na fonte.
