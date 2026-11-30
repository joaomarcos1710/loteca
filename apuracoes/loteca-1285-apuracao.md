# Loteca 1285 (especial) — apuração parcial (30/11/2026)

**Status:** jogos encerrados e conferidos; **rateio oficial da Caixa só em 01/12**. Pendente: ganhadores de 14/13, arrecadação, eficiência e caixa final.

## Resultados (90 min)
1 Palmeiras 1x0 Estudiantes (1) · 2 R. Madrid 1x2 Alavés (2) · 3 Botafogo 1x2 Bahia (2) · 4 Everton 1x1 Liverpool (X) · 5 Celta 1x2 Villarreal (2) · 6 Valencia 1x1 Osasuna (X) · 7 Coritiba 2x2 Flamengo (X) · 8 Vitória 2x3 Santos (2) · 9 Arsenal 2x2 City (X) · 10 Corinthians 3x1 Grêmio (1) · 11 Mirassol 3x0 Athletico (1) · 12 Inter 1x0 Bragantino (1) · 13 Atlético-MG 0x1 Vasco (2) · 14 R. Sociedad 2x4 Sevilla (2).
Coluna: `1 2 2 X 2 X X 2 X 1 1 1 2 2` — 4 empates em 14 e 5 empates no total de jogos-chave (4, 6, 7, 9): rodada de muitos X.

## Cartões
| Cartão | Estrutura | Custo | Acertos | Erros |
|---|---|---|---|---|
| Claude | 7D | R$ 256 | **10** | 2, 4, 7, 9 |
| João C | 7D | R$ 256 (total R$ 296 com A e B) | 6 | 2, 3, 4, 6, 7, 9, 13, 14 |
| Vovô bolão | — | — | não lido | — |

Sem 14 nem 13 nos nossos cartões. Prêmio: R$ 0.

## Disputa (parcial)
- **Duelo:** Claude vence (10 x 6, menos custo). Placar acumulado e Vovô a atualizar quando o bolão for lido.
- **Eficiência e caixa:** esperar o rateio.

## Aprendizados (sem mudar método)
1. Os 4 jogos errados em comum (2, 4, 7, 9) foram empates ou zebra em jogos com favorito fraco; três deles X. Rodada rara de empates: ruído, não padrão.
2. Os seis duplos do Claude cobriram 6 acertos que o João perdeu com secos (3, 13) e duplos diferentes (6 não: ambos erraram o X no 6 por um lado diferente).
3. Métrica 2 (log do nº de apostas com 14) **não registrada antes do corte**: falha de processo. Regra para o 1286: gravar antes da terça à noite.
4. `p14`/`e13` dos cartões 1285 ficaram vazios em `dados/cartoes.csv` (rodar `fronteira.py` para preencher).
