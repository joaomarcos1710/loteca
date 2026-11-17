# Loteca 1284 (ESPECIAL) — radar

## Grade oficial (Caixa, conferida 16/11/2026 23h30 BRT)
Fonte: loterias.caixa.gov.br/Paginas/Programacao-Loteca.aspx
- **Prazo: sábado 21/11/2026, 15h.** Apostas abertas desde 17/11. Jogos em 21 e 22/11.
- **Prêmio especial:** estimativa de R$ 3,5 milhões (Vovoteca e Bancada; **confirmar o valor na Caixa**). Acumulado para sorteio especial: R$ 1.446.211,46, publicado no resultado do 1282.
- **Regra especial:** sem ganhador de 14, o prêmio **não acumula**: passa para os ganhadores de 13. Só acumula se ninguém fizer 13.

| Jogo | Mandante | Visitante | Dia |
|---|---|---|---|
| 1 | Palmeiras | Flamengo | sáb |
| 2 | Athletico-PR | Remo | dom |
| 3 | Bahia | Coritiba | sáb |
| 4 | Atlético-MG | Boca Juniors | sáb |
| 5 | Chapecoense | Cruzeiro | sáb |
| 6 | Real Madrid | Celta de Vigo | sáb |
| 7 | Juventus | Venezia | dom |
| 8 | Barcelona | Villarreal | dom |
| 9 | Liverpool | Manchester United | dom |
| 10 | Fluminense | Mirassol | dom |
| 11 | Bragantino | Vasco | dom |
| 12 | Osasuna | Málaga | dom |
| 13 | Atalanta | Inter | dom |
| 14 | Getafe | Atlético de Madrid | dom |

A confirmar: competição e horário de cada jogo, principalmente o jogo 4 (Atlético-MG x Boca: Libertadores? amistoso?).

## Odds (16/11 23h36 – 17/11 00h BRT)
- **Kalshi:** 13 jogos (sem o jogo 4). Jogos brasileiros com spread de 17 a 28 p.p.
- **Polymarket:** 13 jogos (sem o jogo 2). Volume real só nos europeus (US$ 600 a 22,5 mil); nos brasileiros, de US$ 0 a 146.
- Nos jogos com liquidez (6, 7, 8, 9, 12, 13, 14), as duas fontes batem em ≤ 1 p.p.
- **Divergência ≥ 3 p.p.:** jogo 3 (Bahia 60,5 no Kalshi x 55,5 no Polymarket) e jogo 5 (Cruzeiro 58,4 x 52,5). Os dois mercados são finos: falta casa de apostas para confirmar.
- **Arena do AZ** e **Vovoteca**: ainda sem cotas do 1284 (só a programação).
- Script: scripts/loteca_1284.py.

## VovoEnquete 1284 (print do João, 17/11 ~00h, 565 votos: amostra pequena)
1 36,5/40,2/23,4 · 2 85,8/10,4/3,7 · 3 82,0/14,2/3,9 · 4 33,6/37,4/29,0 · 5 6,9/11,9/81,2 · 6 87,4/8,7/3,9 · 7 85,8/10,6/3,5 · 8 87,3/9,4/3,4 · 9 64,3/28,1/7,6 · 10 76,1/17,4/6,6 · 11 31,7/40,2/28,1 · 12 60,9/33,1/6,0 · 13 15,4/21,6/63,0 · 14 7,1/17,7/75,2.

**Público inflado nos favoritos brasileiros** (mercado de liquidez baixa; conferir com bet365):
- Athletico 86 x 57 · Bahia 82 x 57 · Cruzeiro 81 x 55 · Fluminense 76 x 51.

**Valor escondido** (mercado ≥ 15% e multidão bem abaixo):
- Remo 20 x 4 · Coritiba 21 x 4 · Mirassol 24 x 6 · Chapecoense 21 x 7 · Getafe 16 x 7 · Man United 22 x 8 · Málaga 20 x 6.
- Empates: 2 (23 x 10), 3 (22 x 14), 5 (24 x 12), 10 (26 x 17).

**Jogo 1:** a multidão põe o empate na frente (40%). O Flamengo tem 23% na multidão e 31% no mercado (valor).

## Fronteira 17/11 (Kalshi + Polymarket + VovoEnquete n=565)
`python3 scripts/fronteira.py 1284 --especial --arrecadacao 5000000 --acumulado 1446211` (arrecadação e acumulado são suposições).
Não dominadas no topo: 5T R$ 486 (P14 1,74%, triplos 1, 4, 5, 10, 11) · 3D+3T R$ 432 (1,54%) · 1D+4T R$ 324 (1,32%). Núcleo: triplos em 1 (Palmeiras x Flamengo), 4 (final da Sul-Americana) e 11 (Bragantino x Vasco).
O E[prêmio] oscila muito entre estruturas (ex.: 8D com 101%), um sinal de ruído do Monte Carlo com uma enquete de 565 votos. Não usar.

## Rodada de meio de semana (Brasileirão, 18–19/11), pelo Kalshi
- Qua 18/11: Coritiba x Santos · Remo x Chapecoense · Cruzeiro x Palmeiras · Flamengo x Athletico · Grêmio x Bahia.
- Qui 19/11: Vasco x Internacional · Vitória x Bragantino · São Paulo x Fluminense.
- **Atlético-MG e Mirassol não aparecem** na rodada (a confirmar: jogo adiado por causa da final da Sul-Americana?).
- Todos os brasileiros do 1284 têm 3 a 4 dias de descanso até o jogo da Loteca. Para o 1284, o que importa é **quem poupar titulares no meio de semana** e os **cartões e lesões** dessa rodada. Conferir na sexta.
- **Dado útil:** os mercados do Kalshi para a rodada de quarta já estão com spread de 1 a 2,5 p.p. Os jogos do 1284 devem ganhar liquidez do mesmo jeito perto da data. Coletar de novo na sexta e no sábado.
- Europa: a Data FIFA terminou em 17/11, e os europeus não têm jogo no meio da semana; o risco ali é a viagem de volta dos jogadores das seleções (sul-americanos, principalmente).
