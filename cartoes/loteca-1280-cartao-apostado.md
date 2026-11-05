# Loteca 1280 — Cartão apostado

Registrado em 04/11/2026, 07h49 (print do app da Caixa enviado pelo João Marcos), antes do prazo das 16h.

| # | Jogo | Palpite | Tipo | Placar | Resultado | Acerto |
|---|------|---------|------|--------|-----------|--------|
| 1 | São Paulo x Corinthians | 1X | duplo | 0x0 | X | ✅ |
| 2 | Athletico-PR x Vasco | 12 | duplo | 1x3 | 2 | ✅ |
| 3 | Flamengo x Grêmio | 1 | simples | 3x1 | 1 | ✅ |
| 4 | Dortmund x Betis | 1 | simples | 2x1 | 1 | ✅ |
| 5 | Lens x Como | 12 | duplo | 1x9 | 2 | ✅ |
| 6 | Porto x Napoli | 12 | duplo | 4x1 | 1 | ✅ |
| 7 | RB Leipzig x Man City | 2 | simples | 2x3 | 2 | ✅ |
| 8 | Slavia x Arsenal | 2 | simples | 1x2 | 2 | ✅ |
| 9 | Botafogo x Atlético-MG | 1 | simples | 1x0 | 1 | ✅ |
| 10 | Milan x Ferencváros | 1 | simples | qui 05/11 | — | — |
| 11 | Anderlecht x Salzburg | 1X2 | triplo | qui 05/11 | — | — |
| 12 | Crystal Palace x Hoffenheim | 1X2 | triplo | qui 05/11 | — | — |
| 13 | Real Sociedad x Lyon | 1 | simples | qui 05/11 | — | — |
| 14 | Sparta x Bournemouth | 2 | simples | qui 05/11 | — | — |

Placares informados pelo João Marcos (04/11, 20h06–23h29); não conferidos em fonte oficial.

**Estrutura:** 4 duplos + 2 triplos = 2⁴ × 3² = **144 combinações, R$ 288** (a R$ 2,00). Fora das Estratégias A (64) e B (243), mas abaixo do teto de R$ 486. Mesma estrutura do 1279.

**Estimativa do modelo antes dos jogos (probabilidades de 04/11, `loteca_1280.py`/atualização), jogos independentes:**

| Cenário | P(14) | P(≥13) | E[#13] |
|---|---|---|---|
| Atualizado 04/11 | 0,86% (1 em 117) | 6,0% | 0,13 |
| Cotas 02/11 ajustadas | 0,83% (1 em 121) | 5,9% | 0,13 |
| Empate ×1,15 | 0,61% (1 em 163) | 4,6% | 0,10 |
| Encolhido 20% | 0,45% (1 em 224) | 3,6% | 0,07 |

- Melhor 2 triplos + 4 duplos pelo modelo: triplos 1 e 2, duplos 5, 6, 11, 12 → 0,91% (1 em 110), cerca de 7% acima do cartão apostado.
- Secos com maior risco: 9 Botafogo (43% de não ser 1), 4 Dortmund (44%), 13 Real Sociedad (47%), 7 City (40%), 14 Bournemouth (37%).
- Empate descoberto em 10 jogos (todos exceto 1, 11, 12).

## Parcial após 04/11 (9 de 9)

- Coberturas que salvaram: duplo 1X no jogo 1 (deu X), duplo 12 no jogo 2 (deu 2, contra o consenso no 1).
- Ajuste por notícia no jogo 9 (Atlético-MG com reservas, +8 p.p. no 1) confirmado pelo resultado — um caso não prova o ajuste.
- Cartões A recomendado e B do relatório também estavam 9/9.
- Para quinta (secos 10, 13, 14; triplos 11, 12): P(14) ≈ 23% (1 em 4); P(exatamente 13) ≈ 44%; P(≥13) ≈ 68%.
- Se fizer 14: 1 aposta de 14 + 4 de 13 (variações dos 2 triplos). Se errar 1 seco: 1 aposta de 13.
