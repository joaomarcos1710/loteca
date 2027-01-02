# Loteca 1285 (especial) — apuração (30/11/2026)

**Status:** apurado. Portal da Caixa (foto do João, 30/11): **não houve acertador de 14 nem de 13**. Arrecadação **R$ 3.650.212,00**. Acumulado para o 1286: **R$ 1.405.331,62**. Estimativa do 1286: R$ 2.500.000.

## Rateio e o que ele ensina sobre a regra
- Acumulado = 38,5% da arrecadação (55% × 70%), valor bruto. Ou seja, só a faixa de 14 "do concurso" aparece como acumulado; os 10% da faixa de 13 (≈ R$ 200,8 mil) não estão nesse número (destino a confirmar no 1286).
- Minha conta de especial (14 = 90% da premiação, 34,65% líquido) **não bateu** com o que a Caixa publicou. Estimativas de arrecadação que usei (R$ 2,0 mi pelos "vivos" do Vovô; R$ 2,89 mi pelo prêmio) erraram: real R$ 3,65 mi.
- Projeção do Vovoteca (0 de 14; 0–1 de 13, segundo a Bancada) acertou.
- Métrica 2 (previsão de nº de ganhadores) não foi gravada antes do corte: sem pontuação neste concurso.

## Resultados (90 min)
1 Palmeiras 1x0 Estudiantes (1) · 2 R. Madrid 1x2 Alavés (2) · 3 Botafogo 1x2 Bahia (2) · 4 Everton 1x1 Liverpool (X) · 5 Celta 1x2 Villarreal (2) · 6 Valencia 1x1 Osasuna (X) · 7 Coritiba 2x2 Flamengo (X) · 8 Vitória 2x3 Santos (2) · 9 Arsenal 2x2 City (X) · 10 Corinthians 3x1 Grêmio (1) · 11 Mirassol 3x0 Athletico (1) · 12 Inter 1x0 Bragantino (1) · 13 Atlético-MG 0x1 Vasco (2) · 14 R. Sociedad 2x4 Sevilla (2).
Coluna: `1 2 2 X 2 X X 2 X 1 1 1 2 2` — 4 empates em 14 e 5 empates no total de jogos-chave (4, 6, 7, 9): rodada de muitos X.

## Cartões
| Cartão | Estrutura | Custo | Acertos | Erros |
|---|---|---|---|---|
| Claude | 7D | R$ 256 | **10** | 2, 4, 7, 9 |
| João C | 7D | R$ 256 (total R$ 296 com A e B) | 6 | 2, 3, 4, 6, 7, 9, 13, 14 |
| Vovô bolão | 3D + 4T | R$ 1.296 (17 cotas) | 9 | 2, 4, 6, 9, 13 |

Sem 14 nem 13 nos nossos cartões. Prêmio: R$ 0.

## Disputa (parcial)
- **Duelo:** Claude 10 x Vovô 9 x João 6. Claude vence.
- Bolão do Vovô (cupom 25/11): `1X 1 1X2 12 1X2 1 X2 1X2 1 1 1 1 1 1X2`, P(14) 0,401% pelo nosso consenso; eficiência 0,031% por R$ 100 (Claude 0,078%; João C 0,036%).
- **Eficiência:** Claude (P14 0,1995% / R$ 256) > João C (0,0926% / R$ 256; 0,098% / R$ 296 nos três).
- **Caixa:** Claude −R$ 256 (não apostado com dinheiro); João −R$ 296.

## Aprendizados (sem mudar método)
1. Os 4 jogos errados em comum (2, 4, 7, 9) foram empates ou zebra em jogos com favorito fraco; três deles X. Rodada rara de empates: ruído, não padrão.
2. Os seis duplos do Claude cobriram 6 acertos que o João perdeu com secos (3, 13) e duplos diferentes (6 não: ambos erraram o X no 6 por um lado diferente).
3. Métrica 2 (log do nº de apostas com 14) **não registrada antes do corte**: falha de processo. Regra para o 1286: gravar antes da terça à noite.
4. `p14`/`e13` dos cartões 1285 ficaram vazios em `dados/cartoes.csv` (rodar `fronteira.py` para preencher).
