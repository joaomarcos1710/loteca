# Loteca 1290 — prazo, prêmio e desfalques (coleta de 16/12/2026, ~21h BRT)

## Fato confirmado (página oficial da Caixa "Programação Loteca", lida em 16/12)
- **Apostas até as 15h de sábado 19/12/2026** (horário de Brasília). Não é 15h45 (Vovoteca, desatualizado). Jogos de 19/12 a 21/12; apuração terça 22/12 (BNLData). **Conferir no app antes de fechar.**
- Grade oficial = a do `loteca_1290.py` do PR #3, jogo a jogo, mando incluído.
- Prêmio estimado pela Caixa: **R$ 3.500.000**. Concurso de **final 0**.
- Regra de premiação (página da Caixa): 55% da arrecadação; 70% para 14, 10% para 13, 10% acumulado para finais 0/5, 10% para especiais. Sites que citam 70/15/15 estão desatualizados.

## Estimativa estatística (a conferir)
- BNLData publica "acumulado para o concurso 1290 (final zero): R$ 2.485.346,87" e "Especial: R$ 432.715,44". Conta: 1.199.267,77 (acumulado do 14) + 26,95% × 3.166.470 (1289) = R$ 2.052.631,44; somando o especial (432.715,44) dá R$ 2.485.346,88, **ao centavo**. Ou seja, o número "final zero" parece ser o acumulado da 1ª faixa mais a reserva do especial, e não uma reserva separada de final 0. Interpretação minha, não confirmada pela Caixa.
- Reserva de final 0 (Loto Calculada, até o 1288): R$ 310.806,35; mais ~5,5% da arrecadação do 1289 (R$ 174 mil) dá ~R$ 485 mil.
- Prêmio do 14 no 1290 ≈ 2.052.631 (acumulado) + ~485.000 (reserva final 0) + 26,95% × arrecadação do 1290. Com a estimativa de R$ 3,5 mi, a arrecadação implícita é ~R$ 3,6 mi (suposição; final 0 costuma vender mais).
- **Distribuição obrigatória em final 0?** O manual da Caixa (2020) diz que, sem 14 nos finais 0/5, o prêmio acumula. O CLAUDE.md registra que o 1265 (final 5) distribuiu. Conflito não resolvido: rodar `fronteira.py` nos dois modos (`--especial` ou não).

## Desfalques (Ruled Out, Squawka, Arenarete, StartingEleven, 16/12). Sem coletivas nem onze oficial ainda.
| Jogo | Achado |
|---|---|
| 1 Barcelona x R. Sociedad (sáb 17h) | Barça sem Yamal, De Jong, Bardghji, Abdelkarim; Pedri (adutor) dúvida; Koundé e Cancelo dúvidas; Espart de volta. Sociedad sem Óskarsson e Barrenetxea; Odriozola voltando |
| 2 Roma x Juventus (sáb 16h45) | Roma sem Wesley, Molina, Mancini, Pellegrini; Rensch dúvida. Juve sem Cabal, Locatelli, Grabara, K. Thuram (Milik também listado) |
| 3 Fiorentina x Bologna, 8 Torino x Cagliari, 11 Genoa x Udinese, 12 Atalanta x Napoli | **Não coletado** (fora das páginas consultadas) |
| 4 Rayo x Málaga | 6 desfalques no total (sem nomes lidos) |
| 5 Brighton x Ipswich | 4 fora, 5 dúvidas (sem nomes lidos) |
| 6 Forest x Everton | 3 fora, 1 dúvida (sem nomes lidos) |
| 7 Sunderland x Palace | 9 fora, 4 dúvidas (sem nomes lidos) |
| 9 Celta x Atlético | 8 fora, 2 voltando (sem nomes lidos) |
| 10 Arsenal x Man United | Arsenal sem Saka (volta ~30/12), Zubimendi 50%. United sem Ugarte, Yoro, Sesko, Baleba; Lisandro Martínez estimado para 20/12; De Ligt 50% |
| 13 Chelsea x Aston Villa | Chelsea sem James, Hato, Anselmino, Emegha; João Pedro 25%, Caicedo 50%. Villa sem Onana, Goretzka, Lindelöf; Mings e Ruggeri voltando (75%) |
| 14 Athletic x Betis | 6 fora, 2 dúvidas (sem nomes lidos) |

## Limitações
- Fontes agregadoras de lesões; nenhuma coletiva de técnico lida. Reler na sexta e no sábado de manhã.
- Ajuste por notícia no cartão: zero (regra do João, 17/11). Esta coleta só serve para par do duplo e jogos de alta incerteza.
