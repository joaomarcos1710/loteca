# Loteca 1291: cartão apostado (João)

**Apostado em 26/12/2026 às 09:49:06**, app Loterias CAIXA (iOS), antes do prazo (11h) e dos jogos. Sorteio: 29/12/2026. **Valor: R$ 864,00** (432 combinações), estrutura **4D+3T**.

| Jogo | Marcas | Jogo | Marcas |
|---|---|---|---|
| 1 Newcastle x Man. City | **12** | 8 Man. United x Forest | **12** |
| 2 Everton x Sunderland | 1 | 9 Crystal Palace x Arsenal | 2 |
| 3 Fulham x Brighton | **1X2** | 10 Santa Clara x Estrela | **1X** |
| 4 Ipswich x Brentford | 2 | 11 Marítimo x Braga | 2 |
| 5 Tottenham x Bournemouth | **1X2** | 12 Gil Vicente x Arouca | **1X** |
| 6 Hull x Liverpool | 2 | 13 Porto x Nacional | 1 |
| 7 Coventry x Chelsea | 2 | 14 Benfica x Sporting | **1X2** |

## Diferença para o padrão combinado (4D+2T, R$ 288)
Só o **jogo 14**: o João cobriu 1X2 em vez de seco no 1. Isso triplicou o custo.

| | Padrão 4D+2T | Apostado 4D+3T |
|---|---|---|
| Custo | R$ 288 | **R$ 864** |
| P(14) | 0,743% (1 em 135) | 1,288% (1 em 78) |
| P(14) por R$ 100 | 0,258 pp | 0,149 pp |
| Custo marginal | n/d | R$ 576 a mais por +0,545 pp (**R$ 106 por +0,1 pp**) |

- **Acima do teto de R$ 600** do projeto, sem autorização registrada para este concurso (CLAUDE.md: "Nunca passar de R$ 600 por concurso sem autorização expressa"). Registrado sem alterar a regra.
- **Estrutura dominada no mesmo custo:** a fronteira (`python3 scripts/fronteira.py 1291 --teto 900`) acha 4D+3T com P(14) **1,544%** pondo os triplos em 3, 5 e 12 (duplos 1, 2, 8, 10). O triplo no jogo 14 cobre o resultado mais óbvio, que já valia 57,7%.
- O valor esperado segue negativo; o gasto triplicou sem trazer vantagem de método.
- Na disputa: acertos iguais ao do Claude (cartão teórico 4D+2T, R$ 288) dão o duelo ao Claude pelo menor custo.
- **Probabilidades:** consenso de 25/12 (Kalshi, Polymarket e Bolsa Vovoteca), jogos independentes.

*Os dados pessoais do comprovante (nome, CPF, código) não foram copiados para o repositório.*

**Confirmado pelo João em 26/12/2026:** a cobertura 1X2 no jogo 14 foi decisão dele. Decisão registrada, sem mudar a regra do teto de R$ 600.
