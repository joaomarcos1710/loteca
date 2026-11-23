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

## Vídeo "Loteca 1284: Os Detalhes que Quase Ninguém Percebe" (canal LOTECA – Informações dos Jogos da Semana, 15/11) — opinião
Transcrição da legenda automática (pt) obtida pela API de dados da Firecrawl em 17/11. Vídeo de 12 min.
**Palpite (placar plausível):** 1 Palmeiras 1x1 Flamengo · 2 Athletico 2x0 · 3 Bahia 2x0 · 4 Atlético-MG 1x1 Boca · 5 Chape 0x2 Cruzeiro · 6 Real 3x0 · 7 Juve 2x0 · 8 Barça 3x1 · 9 Liverpool 2x1 · 10 Flu 2x0 · 11 Bragantino 1x1 Vasco · 12 Osasuna 2x0 · 13 Atalanta 1x2 Inter · 14 Getafe 0x1 Atlético.
**Cotas citadas (casa não identificada; só a do favorito na maioria dos jogos):** Athletico 1,48 · Bahia 1,38 · Atlético-MG 3,50 / X 3,00 / Boca 2,30 · Cruzeiro 1,61 · Real 1,24 · Juve 1,36 · Barça 1,25 · Liverpool 1,79 · Flu 1,70 · Bragantino 2,16 / X 3,50 / Vasco 3,10 · Osasuna 1,75 · Inter 1,62 · Atlético 1,64.
- **Sinal útil (a confirmar com a bet365):** nos favoritos brasileiros, essas cotas implicam mais favoritismo que o Kalshi, de liquidez baixa. Athletico ~65% (Kalshi 57), Bahia ~70% (60), Flu ~57% (51). Se a bet365 confirmar, o "público inflado" desses jogos é menor do que parecia.
- **Afirmações a conferir:** final em Barranquilla (Colômbia), campo neutro; Flamengo líder com 76 e Palmeiras 73; "Inter com Champions 1 dia depois" (provável erro de transcrição; conferir o calendário).
- Não entra no modelo: a casa não é identificada e o 1X2 está incompleto.

## Clube da Aposta (clubedaposta.com, "atualizado em 16/11/2026")
https://clubedaposta.com/loterias/palpites-loteca/palpites-loteca-1284-palpites-loteca-semana/
- **1X2 de 10 jogos**, odds "reunidas" de casa **não identificada** (widget odds.show). São os mesmos números citados no vídeo do canal LOTECA. Entrou como 3ª fonte no consenso, com esse aviso.
- 1 Palmeiras 2,33 / 3,22 / 3,12 · 2 Athletico 1,48 / 4,20 / 6,25 · 3 Bahia 1,38 / 4,75 / 7,00 · 4 Atlético-MG 3,35 / 3,00 / 2,25 · 6 Real 1,19 / 6,90 / 13,00 · 7 Juve 1,35 / 5,00 / 7,80 · 8 Barça 1,20 / 7,20 / 10,50 · 10 Flu 1,70 / 3,70 / 4,70 · 11 Bragantino 2,16 / 3,50 / 3,10 · 12 Osasuna 1,75 / 3,60 / 4,50.
- Não traz palpite seco/duplo/triplo nem argumentos factuais.
- **Divergência com os mercados de previsão nos favoritos brasileiros:** Bahia 69% (Kalshi 60, Polymarket 55), Athletico 64% (Kalshi 57), Flu 56% (Kalshi 50, Polymarket 49,5). A casa é a fonte com liquidez nesses jogos; a decisão final espera a bet365 e a Bolsa.

## Fronteira 17/11 (Kalshi + Polymarket + Clube da Aposta; enquete n=565)
5T R$ 486: P14 1,95% (triplos 1, 4, 5, 10, 11) · 3D+3T R$ 432: 1,77% (T 1, 4, 11 · D 5, 10, 12) · 1D+4T R$ 324: 1,51% (T 1, 4, 5, 11 · D 10) · 4T R$ 162: 1,02% (T 1, 4, 5, 11). Dominadas: 5D, 6D, 7D, 8D, 5D+1T, 6D+1T, 5D+2T. P(14) subiu ~0,2 p.p. em relação à rodada anterior porque a casa deu mais força aos favoritos brasileiros 2 e 3.

## Atualização de 17/11, 18h50 (protocolo versão 1 em vigor)
- **Kalshi novo** (`dados/odds/kalshi_2026-11-17_1847/1848_BRT.csv`). Movimento desde 16/11 23h36: Chapecoense x Cruzeiro foi de 58,4% para 65,6% no Cruzeiro; Palmeiras subiu de 38,8% para 40,5%. Jogos brasileiros seguem com spread de 11 a 27 p.p. (preço pouco confiável).
- **Bolsa Vovoteca 1284** publicada ("mercado europeu 17/11/26", cotas médias). Entra na média por decisão do João. **Jogo 12 fora:** a imagem traz Osasuna 3,27 / 4,06 / Málaga 2,16, o inverso das outras três fontes (Osasuna ~55%). Provável erro da imagem; conferir quando o Vovô republicar.
- **Consenso (Shin):** 1 Palmeiras 40,0/29,2/30,8 · 4 Atlético-MG 27,1/30,7/42,2 · 11 Bragantino 43,7/26,2/30,2 · 10 Fluminense 53,8/25,3/20,9 · 12 Osasuna 54,6/25,7/19,7.
- **Fronteira (`--especial`):** 5T em 1, 4, 10, 11 e 12 → P(14) 2,17% (R$ 486). 1D+3T (R$ 108) → 0,94%. 4T (R$ 162) → 1,18%. Ainda preliminar: falta a rodada de meio de semana (18 e 19/11).
- **Comentários do Vovoteca (colados pelo João, opinião):** Palmeiras x Flamengo "tem cara de empate"; enquete do 1284 "indo para mil votos"; no placar do Vovô, com 7 jogos e nenhuma surpresa, 16.998 apostas seguiam vivas para o 14 no 1283. Sobre o 1283: Gibraltar x Malta era jogo para cumprir tabela (Malta já classificada), e esse contexto não estava marcado no nosso registro.

## Visita 2026-11-17 18:50 (BRT)
- **Link:** https://vovoteca.com/ (consulta às 18h50). Post mais recente continua sendo o de 14/11 ("Loteca 1283: Placar-Rateio / 1284: Loteca Especial"), atualizado; nenhum post novo.
- **Fato:** concurso em aberto é o 1284, prazo sábado 21/11 15h (programação da Caixa, conferida em 16/11; a página do Vovoteca não traz o prazo em texto).
- **Fato (imagem lida hoje):** Bolsa do 1284 publicada, já registrada na seção acima. `1284-analisando.png` e `1284-desempenho.png` ainda não existem (404).
- **Vovô (dado do placar dele):** 1283 marcado como finalizado; com 7 jogos, 16.998 apostas seguiam vivas para o 14. Rateio oficial do 1283 (ganhadores de 14 e 13): não consta.
- **Enquete do 1284:** não legível na página (só para quem vota; não votamos). Leitor citou "indo para mil votos".
- **O que mudou desde a visita anterior:** só a Bolsa. Sem outras novidades.

## Prazo confirmado pelo João (17/11, texto da Caixa)
- **Fato:** "Período de apostas: 17/11/2026 até as 15h do dia 21/11/2026. Realização dos jogos: 21/11/2026 a 22/11/2026." Bate com a programação conferida em 16/11.
- **Hora de corte do protocolo versão 1 para o 1284:** sábado 21/11, 15h. Nada coletado depois entra na previsão.

## VovoEnquete 1284 com 1.077 votos (print do João, 17/11 ~19h)
- Substitui o retrato de 565 votos (mesma enquete, votos cumulativos). Quase não mudou: maior variação foi o empate de Atalanta x Inter (21,6% → 25,1%).
- **Divergência multidão × mercado (um sinal só, de rateio; não é probabilidade):**
  - multidão muito acima do mercado no favorito: Athletico-PR (+23), Fluminense (+22), Cruzeiro (+21), Bahia (+18), Atl. de Madrid (+15), Juventus (+13);
  - multidão acima do mercado no **empate**: Bragantino x Vasco (+13) e Palmeiras x Flamengo (+11);
  - mercado bem acima da multidão: Boca Juniors (42 x 28), Bragantino (44 x 33), Flamengo (31 x 23), Man. United (23 x 8), Mirassol (21 x 7), Málaga (20 x 6).
- Sinais marcados e **não usados** para mexer em probabilidade (protocolo versão 1): todos os acima.

## Calendário dos 28 times: antes e depois do 1284 (pesquisa de 17/11, ~19h10)
Fontes: Kalshi (Brasileirão), UEFA.com (tabelas da fase de liga de Champions, Europa League e Conference League), imprensa (final da Libertadores).

**Antes (18 e 19/11):**
- Europa: sem jogos de clubes. Foi data Fifa (seleções em 16 e 17/11); o risco é desgaste e viagem de quem foi convocado.
- Brasil, quarta 18/11: Coritiba x Santos · Remo x Chapecoense · Cruzeiro x Palmeiras · Flamengo x Athletico-PR · Grêmio x Bahia.
- Brasil, quinta 19/11: Vasco x Internacional · Vitória x Bragantino · São Paulo x Fluminense.
- Não achei jogo de Atlético-MG, Mirassol e Boca Juniors nesses dias (conferir).

**Depois:**
- Champions, terça 24/11: Real Madrid x PSV.
- Champions, quarta 25/11: Sabah x Barcelona · Slavia Praga x Villarreal · Atlético de Madrid x Viking · Club Brugge x Liverpool · Sporting x Manchester United · Inter x Stuttgart.
- Europa League, quinta 26/11: Juventus x Omonia · Celta x Bournemouth.
- Conference League, quinta 26/11: Borac x Atalanta · Iberia Tbilisi x Getafe.
- Sem competição europeia: Venezia, Osasuna, Málaga.
- Brasil: Chapecoense x Palmeiras na terça 24/11 (Kalshi). **Final da Libertadores no sábado 28/11: Palmeiras x Estudiantes, em Montevidéu.** O Flamengo caiu na semifinal para o Estudiantes, nos pênaltis.
- Restante da rodada brasileira de 24 a 26/11: não levantado.

**Leitura (opinião, a conferir com as escalações):** o Palmeiras tem 4 jogos em 11 dias (18, 21, 24 e 28/11); é o time com mais motivo para rodar elenco. A afirmação do vídeo "Inter com Champions 1 dia depois" estava errada: o jogo é 3 dias depois (quarta 25/11).
- **Complemento (Kalshi, 17/11 19h):** na semana seguinte, Chapecoense x Palmeiras (ter. 24/11), Atlético-MG x Corinthians (qua. 25/11) e Fluminense x Cruzeiro (sex. 27/11). Os demais brasileiros da grade só voltam a jogar em 28 e 29/11 (Botafogo x Bahia, Coritiba x Flamengo, Internacional x Bragantino, Mirassol x Athletico-PR, Atlético-MG x Vasco). Remo não apareceu na lista.

## Notícias dos jogos (pesquisa de 17/11, ~19h40). Ainda cedo: a rodada de meio de semana é em 18 e 19/11
Protocolo versão 1: notícia **não mexe na probabilidade**; marca incerteza e define a hora da coleta das cotações. Tudo abaixo é de imprensa (não de comunicado oficial), salvo indicação.

**1 Palmeiras x Flamengo**
- Palmeiras (fato, vários veículos em 17/11): Piquerez (coxa, lesão na seleção; sem prazo, pode perder a final de 28/11), Murilo (coxa esquerda, dúvida para a final) e Paulinho (panturrilha) fora. Contra o Cruzeiro (18/11), Gustavo Gómez e Mauricio não chegam a tempo da seleção; a escalação provável é de maioria reserva.
- Flamengo (fato): líder com 76 pontos, 5 vitórias seguidas; técnico Leonardo Jardim. Plata e Valencia com o Equador (uma fonte) × Plata titular (outra): **divergência**. Paquetá (joelho) é dúvida; Danilo: fontes divergem (volta × mais semanas fora por fraturas na mandíbula).
**2 Athletico-PR x Remo**
- Athletico (fato): Viveros (expulso) e Dantas (3º amarelo) suspensos contra o Flamengo em 18/11, logo voltam para o Remo. Mendoza e Esquivel são dúvidas (dores). 5º lugar, 54 pontos, 4 jogos sem vencer. Remo: 29 pontos (zona de rebaixamento, a conferir); desfalques não encontrados.
**3 Bahia x Coritiba**
- Bahia: só Léo Vieira em tratamento (uma fonte). Coritiba: nada encontrado.
**4 Atlético-MG x Boca Juniors (final da Sul-Americana, Barranquilla, sáb. 21/11, 20h; fonte divergente diz 19h30)**
- Atlético-MG: Alan Franco fora (suspenso, segundo a imprensa argentina; lesionado, segundo a brasileira): **divergência**. Dúvidas: Maycon, Victor Hugo, Thiago Borbas, Lyanco. Em 13/11 eram 8 desfalques contra o Mirassol. Técnico: Eduardo Domínguez.
- Boca: Milton Delgado com entorse leve no joelho (deve jogar); Lautaro Blanco é a principal dúvida. Técnico: Arruabarrena. Provável: Montero; Lozano, Di Lollo, Herrera, Blanco; Ascacibar, Paredes, Delgado; Villa, Merentiel e um terceiro atacante.
**5 Chapecoense x Cruzeiro**
- Cruzeiro (para 18/11): suspensos Jonathan Jesus e Kauã Moraes; Wesley fora (STJD); lesionados João Marcelo, Sinisterra, Gabriel Pec; Felipe Morais em dúvida. Técnico: Artur Jorge. Chapecoense: nada encontrado (briga contra o rebaixamento).
**6 Real Madrid x Celta** · **8 Barcelona x Villarreal** · **14 Getafe x Atlético de Madrid**
- Imprensa espanhola de 16/11 ("vírus Fifa"): há lesionados da data Fifa nos três grandes, mas os resultados da busca **misturam artigos de datas diferentes** e nomes que não consegui conferir. Não registrar nomes sem checar no clube. Barcelona espera recuperar Dani Olmo e Koundé para o Villarreal (uma fonte). Uma página lista Real Madrid x Celta em 22/11; o Kalshi dá 21/11 17h: **conferir a data**.
**9 Liverpool x Manchester United**
- United: novo técnico (Pochettino, no lugar de Carrick); Ugarte (joelho, grave) e Baleba (posterior) fora; Shaw e Rashford podem voltar. Liverpool (técnico Iraola): Van Dijk saiu da seleção, Szoboszlai (joelho) e Gravenberch (calcanhar) em observação; Frimpong em recuperação.
**10 Fluminense x Mirassol** · **11 Bragantino x Vasco**
- Fluminense: Savarino e Canobbio (seleções em 17/11) são dúvidas para 19/11. Mirassol, Bragantino e Vasco: nada encontrado ainda.
**7 Juventus x Venezia · 12 Osasuna x Málaga · 13 Atalanta x Inter:** nada confiável encontrado ainda.

**Pendências para quinta/sexta:** escalações de 18 e 19/11 (quem poupou, cartões, lesões), comunicados oficiais, data de Real x Celta, e Itália.

## Vídeo "A Bancada da Loteca #23" (Vovoteca TV, publicado em 17/11; transcrição lida em 17/11 à noite)
Link: https://www.youtube.com/watch?v=258pyLHjg3U · 25min56 · legenda automática (tem erros: diz "35 milhões" onde é 3,5 milhões). **Tudo abaixo é opinião dos apresentadores** (Matheus e Paulinho) ou afirmação a conferir; não é fonte independente.
- **Bolões da Bancada:** dois, um "mais seguro" e um "caça-zebra". O caça-zebra busca o **empate em Barcelona x Villarreal**. Cartões ainda não lidos (imagens `1284-bancada*.png`).
- **Palpites de empate:** jogo 11 Bragantino x Vasco ("cara de empate"), jogo 12 Osasuna x Málaga ("cara de empate", "tome cuidado"), jogo 10 ("não descartaria o empate"), jogo 4 ("pode ir para os pênaltis"; na Loteca vale o empate dos 90 minutos).
- **Jogo 1:** "muita gente vai de triplo"; Palmeiras venceu o Flamengo por 3 a 0 no primeiro turno; Flamengo líder com duas vitórias a mais (empate em pontos favorece o Flamengo). **A conferir:** Palmeiras também na final da Copa do Brasil (mais um compromisso no calendário).
- **Afirmações de tabela, a conferir:** Athletico-PR 5º e 4 jogos sem vencer; Remo "praticamente rebaixado" (6 vitórias, 57 gols sofridos); Coritiba 5º melhor visitante, 42 pontos; Atlético-MG 7º com 51 pontos, 4 jogos sem vencer e mal fora de casa; Boca campeão argentino; Chapecoense já rebaixada; Cruzeiro 3º, 4 vitórias seguidas; Real Madrid (técnico Mourinho) com 5 vitórias seguidas, 3 pontos atrás do Barcelona; Celta 11º, 7 empates, 10 gols sofridos; Juventus 7º; Venezia com 6 pontos em 11 jogos; Liverpool 4º; Manchester United 18º, 1 vitória em 10; Fluminense 4º (técnico Marcão); Mirassol ainda com risco de queda; Vasco 13º, 44 pontos; Osasuna 16º; **Málaga lanterna, sem vitória**; Inter 2º; Getafe pior ataque; Atlético de Madrid 3º.
- **Leitura nossa:** "Málaga lanterna sem vitória" reforça que a cota da Bolsa no jogo 12 (Málaga favorito) é erro de imagem. O vídeo diz que a rodada de meio de semana "não vai interferir muita coisa"; as notícias de 17/11 sobre o Palmeiras (três lesionados, time reserva contra o Cruzeiro) dizem o contrário para o jogo 1.

## Cotações de 17/11, 22h35 a 22h40 (Kalshi e Polymarket novos)
- **Jogo 1 mexeu depois das notícias do Palmeiras:** Kalshi foi de 40,5/31,0/28,5 (18h47) para **36,5/29,7/33,8** (22h35). Polymarket: 34,5/31,0/35,0 (spread de 14 a 23 p.p., volume ~US$ 30: pouco confiável). Consenso: 38,0/29,2/32,8, puxado para cima por Bolsa e Clube da Aposta, que são de 16–17/11 e ainda dão ~40% ao Palmeiras. **As fontes do consenso têm idades diferentes.**
- Jogo 5: Cruzeiro subiu para 62,7% no consenso (Kalshi 65,6, Polymarket 64,5). Demais jogos: variação menor que 1 p.p.
- **Liquidez (Polymarket):** jogos europeus com spread de 1 p.p. e volume de US$ 0,6 mil a 25 mil; jogos brasileiros com spread de 11 a 39 p.p. e volume perto de zero. Kalshi nos brasileiros: spread de 11 a 27 p.p. Jogo 4 não achado no Polymarket nesta coleta (mantido o valor de 17/11 00h); jogo 2 sem mercado.
- **Fronteira (`--especial`):** 4D R$ 32 → 0,38% · 3T R$ 54 → 0,68% · 1D+3T R$ 108 → 1,02% · 4T R$ 162 → 1,27% · 1D+4T R$ 324 → 1,87% · 3D+3T R$ 432 → 2,11% · 5T R$ 486 → 2,33% (triplos em 1, 4, 10, 11 e 12).
- Novo script `scripts/polymarket.py` (ponto médio, spread e volume por jogo).

## LotequeirosBR (blog parceiro), consulta de 17/11 ~22h50
- Link: https://lotequeirosbr.blogspot.com/ . Único conteúdo do 1284: o post "Loteca Especial 1284 no YouTube" (atualizado em 17/11), que só aponta para o vídeo da Bancada #23 já lido. Sem imagem dos cartões dos bolões.
- Os posts de palpite jogo a jogo ainda são os do 1281 (publicados na sexta 06/11). Padrão observado: os do concurso novo saem na sexta. Voltar em 20/11.

## Vídeo "Palpites do Vilas: Loteca 1284" (canal palpitesdovilas, publicado em 16/11; transcrição lida em 17/11 à noite)
Link: https://www.youtube.com/watch?v=FybB7MKKMEA · 14min46 · legenda automática com muitos erros. **Opinião de um apresentador; gravado antes das notícias de lesão do Palmeiras.** Os percentuais que ele cita são dele (nem sempre somam 100) e não entram como fonte.
- **Palpites:** 1 triplo · 2 Athletico-PR · 3 Bahia · 4 "duplo aberto" (1 ou 2) · 5 Cruzeiro · 6 Real Madrid · 7 Juventus · 8 Barcelona · 9 Liverpool · 10 Fluminense · 11 cobertura múltipla (a legenda não deixa claro qual) · 12 Osasuna · 13 Inter com empate (X2) · 14 Atlético de Madrid.
- **Calendário (bate com o Kalshi):** jogos 1, 3, 4, 5 e 6 no sábado; 2 e 7 a 14 no domingo. Reforça que Real Madrid x Celta é no **sábado 21/11**. A rodada 35 do Brasileirão termina em 19/11; Mirassol 0x0 Atlético-MG foi em 14/11.
- **Retrospectos citados, a conferir:** Bahia x Coritiba na Bahia: 20 jogos, 5 vitórias do Bahia, **14 empates**, 1 do Coritiba; Palmeiras x Flamengo em São Paulo: 22-18-12 em 52 jogos; Chapecoense x Cruzeiro em Chapecó: 7-2-4; Bragantino x Vasco: 3-6-3 em 12 jogos; Atlético-MG x Boca: último encontro 0x0 (Libertadores 2021).
- **Contradição entre os dois vídeos:** o Vilas diz que o Barcelona "ganhou do Real Madrid"; a Bancada diz que o Barcelona perdeu o clássico para o Real. Não usar nenhum dos dois sem conferir.

## Notícias, complemento de 17/11 ~23h (lacunas da busca das 19h40)
Imprensa e sites de escalação provável; nada oficial. Notícia não mexe na probabilidade (protocolo versão 1).
- **7 Juventus x Venezia** (dom. 22/11, 8h30 de Brasília): Juventus sem Kalulu (coxa, volta em dezembro) e com ausências longas de Yildiz, Locatelli, Thuram e Grabara; Celik e Zhegrova em dúvida; Conceição, Cambiaso e Nico González voltam. Técnico: Spalletti. Sem suspensos nos dois times. Venezia treinado por Nicola. (Tuttosport 17/11, TuttoJuve, Juventusnews24.)
- **12 Osasuna x Málaga** (dom. 22/11, 14h30 de Brasília): Osasuna sem Aitor Fernández; Bretones fora ou em dúvida (fontes divergem); Aimar Oroz e Del Castillo em dúvida. Málaga sem Lobete, Rafita Garrido e Aarón Ochoa; Aznou suspenso; Juan Cruz em dúvida. (Sites de fantasy: Comunio, Jornada Perfecta, FútbolFantasy.)
- **5 Chapecoense** (para 18/11): Rafael Carvalheira (ligamento cruzado) e Maurício Garcez (perna) fora. **2 Remo** (para 18/11): Marllon suspenso (volta contra o Athletico), João Lucas fora (ligamento do joelho), Gabriel Poveda (coxa); Jaderson e Matheus Felipe em dúvida. (OGol, Trivela, Futebol Interior.)
- **1 Palmeiras, calendário (fato, CNN Brasil e Gazeta Esportiva):** final da **Copa do Brasil em jogo único, domingo 06/12, em Brasília, contra o Grêmio**. Sequência: Cruzeiro (18/11), Flamengo (21/11), Chapecoense (24/11), final da Libertadores (28/11), final da Copa do Brasil (06/12).
- **13 Atalanta x Inter, 11 Bragantino x Vasco, 3 Coritiba, 10 Mirassol:** nada do jogo deste fim de semana ainda. Na Itália, as prováveis saem de quinta a sábado. Vasco: técnico Renato Gaúcho (título de matéria; desfalques não lidos).

## Visita 2026-11-18 ~09h50 (BRT), rotina diária
- **Post novo (17/11):** "Loteca 1284: Prognósticos-Estatísticas-Matriz / Bolões oficiais" (38 comentários). Prazo, prêmio e enquete: não constam no texto.
- **Imagem `1284-MATRIZ-PRO.png`: NÃO é cartão de bolão.** É anúncio de um simulador de desdobramentos pago ("Matriz Pro", 5 triplos + 4 duplos + 5 secos, com a promessa "garantia de 13 pontos"). Não entra como referência de cartão nem como fonte. A promessa é de venda, sem base que a sustente: a matriz não garante nada.
- **Imagem `1284-grade-2.png`:** grade, já registrada.
- **Bancada e Vovô:** nenhum cartão do 1284 publicado ainda (sem `1284-bancada*.png` nem `1284-bolao-vovoteca.png`).
- **Sem novidades relevantes** para as fichas (sem enquete, sem cotas Bolsa novas, sem notícia confirmada).

## Cotações de 18/11, 19h18 a 19h20 (Kalshi e Polymarket)
- **Jogo 3 Bahia x Coritiba mexeu forte:** Kalshi Bahia 61,5% → **69,7%** (Coritiba 16,3 → 11,8). Polymarket Bahia 68,0%, spread de 14 p.p. A causa não foi identificada (sem notícia confirmada nesta coleta); conferir escalações de sábado.
- **Jogo 1:** Palmeiras 36,5 → 38,9 no Kalshi; Flamengo 33,8 → 33,2. Polymarket Palmeiras 37,0 / Flamengo 31,5. Consenso: 39,6 / 28,2 / 32,2.
- **Jogo 5:** Cruzeiro 65,6 → 66,1 (Kalshi). Demais jogos: variação menor que 2 p.p.
- **Liquidez:** Polymarket continua com spread alto nos brasileiros (11 a 25 p.p.) e volume perto de zero; Fluminense x Mirassol com spread de 25 p.p.
- **Fronteira (`--especial`), recalculada:** 1D R$ 4 → 0,11% · 1T R$ 6 → 0,14% · 1D+3T R$ 108 → 1,15% · 4T R$ 162 → 1,45% · 3D+3T R$ 432 → 2,37% · 5T R$ 486 → 2,66%. Estruturas com triplo no jogo 3 subiram (o Bahia ficou mais favorito).

## Comentários do post 1284 (17–18/11, 40 comentários colados pelo João). Opinião de leitor e do Vovô; não é fonte.
- **Arrecadação do 1283 confirmada pelo cálculo:** 764.635 apostas × R$ 2,00 = R$ 1.529.270, bate com o total publicado.
- **Possível mudança no acumulado do 1284 (alegação, não confirmada):** dois leitores (comentários 4 e 24) dizem que a Caixa somou ao acumulado do 1284 o valor reservado ao 1285 (concurso especial de final 5, que tinha ~R$ 265 mil). Se for verdade, a estimativa de R$ 3,5 milhões pode incluir dinheiro que seria do 1285. Não consegui confirmar: a página da Caixa que li não mostra os acumulados separados. **Conferir no app antes de qualquer decisão que dependa do valor do prêmio.**
- **Jogo 12 (Osasuna x Málaga):** um leitor perguntou se a cota da Bolsa estava invertida; o Vovô respondeu que vai verificar. Confirma a nossa exclusão da Bolsa nesse jogo.
- **Pagamento online:** leitores relatam erro de tokenização ao pagar a Loteca com cartão de crédito no site da Caixa. Verificar antes de sexta-feira se o pagamento funciona.
- **Previsões de leitores e do Vovô:** a afirmação de que "o Vovô acertou na mosca" é elogio de leitor. O Vovô diz ter usado enquete + Bolsa. Sem valor como evidência.
- **Favoritos citados por um leitor:** Bahia, Cruzeiro, Fluminense, Liverpool e Osasuna. Opinião, sem fonte.
- **Boca x Atlético-MG:** um leitor diz que o Boca tem 6 vitórias seguidas e o Atlético está 7 jogos sem vencer. A conferir.

## Cotações de 18/11, 20h02 (Kalshi e Polymarket)
- Mudanças pequenas: Chapecoense x Cruzeiro (Cruzeiro 65,9 Kalshi), Getafe x Atlético (Atlético 61,9 Kalshi), Polymarket em Palmeiras, Bragantino x Vasco e Fluminense (até 1 ponto).
- Bolsa do Vovô de 17/11 (imagem já lida): sem mudança; jogo 12 continua invertido e fora do consenso.
- Fronteira: sem mudança relevante. Consenso e volante atualizados.

## Bolões de lotéricas (referência, sem compra), 18/11
- Cinco anúncios de bolões vendidos por lotéricas (Arena da Sorte, Reginato, Planalto, Britânia e outro com código online). Não usados como cartão.
- **Taxa de 35% em todos:** tarifa de serviço = 35% do valor oficial da cota (conferido em três recibos). Bolão de 6 duplos e 2 triplos: 15 cotas de R$ 103,67 = R$ 1.555, contra custo oficial de R$ 1.152 (1,35×). Bolão do Vovô: 12 cotas de R$ 97,20 = R$ 1.166, contra R$ 864 (1,35×).
- **Efeito:** cada real pago num desses bolões devolve em média 0,39 ÷ 1,35 ≈ 0,29, antes do imposto.
- O custo registrado no banco para a Bancada (R$ 1.152) é o oficial; quem paga o bolão, paga R$ 1.555.
- Recibos não verificáveis na imagem. Nenhum deles foi usado como evidência de bolão existente.

## VovoEnquete 1284 com 1.822 votos (print do João, 18/11 ~20h)
- Substitui a de 1.077 votos (votos cumulativos). Maior mudança: Palmeiras x Flamengo (multidão 35,7 / 42,0 / 22,3, antes 36,7 / 40,6 / 22,7) e Atlético-MG x Boca (31 / 42 / 27, empate subiu).
- Divergências multidão × mercado no empate: jogo 1 (42% x 28%), jogo 4 (42% x 31%), jogo 11 (40% x 27%).
- Favorito inflado: Athletico-PR (+21), Bahia (+10), Juventus (+10), Atlético de Madrid (+12), Cruzeiro (+16).
- Sinal de rateio, não de probabilidade. Não entra na média de probabilidade.

## Resultados de quarta 18/11 (busca às 23h19; PROVISÓRIO, confirmar com a rotina das 23h50)
- Flamengo 2 x 1 Athletico-PR (VAVEL, fim de jogo): Kerwin abriu, Carrascal empatou, Jorginho virou de pênalti. Relevante para o jogo 1 (Palmeiras x Flamengo): o Flamengo chega invicto na semana.
- Cruzeiro 2 x 1 Palmeiras (Fox Sports, placar final; a Gazeta mostra linha confusa): o Cruzeiro emenda o 5º triunfo. Relevante para o jogo 5 (Chapecoense x Cruzeiro) e para o desgaste do Palmeiras.
- Coritiba 0 x 1 Santos (manchete da Gazeta): Santos gol no fim.
- Remo x Chapecoense: 2 x 0 para o Remo (Gazeta, não confirmado).
- Corinthians 4 x 0 Botafogo: visto ao vivo aos 82', não confirmado como final.
- Grêmio x Bahia: só placar parcial (0 x 0) encontrado. Relevante para o jogo 3 (Bahia x Coritiba).
- Não usado para mexer em probabilidade (protocolo versão 1). Odds de sábado seguem como estão até a coleta de quinta.

## Rotina das 23h50 de 18/11: resultados de quarta NÃO confirmados
- Busca de placares finais (23h50 e depois): não encontrei placar confirmado para Coritiba x Santos, Grêmio x Bahia, Remo x Chapecoense nem Cruzeiro x Palmeiras de 18/11. Os resultados das buscas eram de temporadas anteriores.
- **Correção ao radar de 23h19:** o Flamengo 2 x 1 Athletico (VAVEL) e o Cruzeiro 2 x 1 Palmeiras (Fox Sports) não foram confirmados em segunda fonte. Há manchetes conflitantes sobre o Cruzeiro x Palmeiras (uma diz que o Cruzeiro venceu e tomou a liderança do Palmeiras; outra diz que o Palmeiras venceu e manteve a disputa). Tratar tudo isso como não confirmado.
- Título do Brasileirão: não confirmado como matemático; depende da tabela oficial.
- Próxima tentativa de placares: quinta à noite, junto com os jogos de Vasco x Internacional, Vitória x Bragantino e São Paulo x Fluminense.

## Visita 2026-11-19 18:48 (BRT), rotina diária
- Posts recentes: continua o de 17/11 ("Loteca 1284: Prognósticos-Estatísticas-Matriz / Bolões oficiais"), agora com cerca de 90 comentários (eram 40 quando colados pelo João). Nenhum post novo desde 17/11.
- Prazo, prêmio, bolões, enquete e cotas Bolsa do 1284 na página inicial: não constam como texto. Imagens do post (matriz-anúncio e grade) não mudaram.
- Sem novidades relevantes para as fichas. Nenhum aviso ao João.

## Cotações bet365 via Arena do AZ (19/11, atualização 07h00) — nova fonte no consenso
- Fonte: https://arenadoaz.com/2026/11/17/loteca-1284-cotacoes-probabilidades/ (imagem Cotacoes-Probabilidades-32.png, lida em 19/11). Tabela de cotas e probabilidades "Arena do AZ" (bet365 segundo a própria tabela). Nenhuma cota arredondada para 1,00.
- Jogo 1 Palmeiras x Flamengo: bet365 2,87 / 3,50 / 2,20 → Flamengo com a maior cota de vitória do mercado hoje. Consenso: 38,1 / 27,6 / 34,2 (era 39,7 / 28,1 / 32,2).
- Jogo 12 Osasuna x Málaga: bet365 1,80 / 3,50 / 4,50, coerente com as outras fontes; a cota invertida da Bolsa continua excluída.
- Consenso atualizado. Fronteira (`--especial --arrecadacao 5000000 --acumulado 1446211`, conforme o pedido da rotina): 1D R$ 4 → 0,11% · 1T R$ 6 → 0,15% · 1D+3T R$ 108 → 1,18% · 4T R$ 162 → 1,49% · 3D+3T R$ 432 → 2,44% · 5T R$ 486 → 2,71%.
- **Pendência:** o acumulado de R$ 1.446.211 e a arrecadação de R$ 5 milhões vêm do pedido da rotina, não de fonte oficial conferida nesta sessão. Conferir na Caixa antes de decidir com base no prêmio.

## Quinta 19/11, 22h07 (BRT): placares confirmados e Kalshi atualizado
- **18/11 (confirmados, ESPN + Folha):** Flamengo 2 x 1 Athletico-PR; Cruzeiro 2 x 1 Palmeiras. Com isso o Palmeiras x Flamengo (jogo 1) pode decidir o título, segundo a Folha. O título não está confirmado como matemático.
- **19/11:** Vitória 2 x 1 Bragantino (Fox Sports); Vasco 2 x 1 Internacional (vídeo de gol da UOL, falta confirmar o placar final); São Paulo x Fluminense em andamento às 22h07.
- **Kalshi (dados/odds/kalshi_2026-11-19_2207_BRT.csv):** jogo 10 Fluminense 53,1 → 59,9 (+6,8); jogo 11 Bragantino 45,1 → 39,8 (−5,3), depois da derrota do Bragantino e da vitória do Vasco. Os europeus mudaram menos de 1 p.p. Os jogos de sábado (1, 2, 3, 5) não aparecem no Kalshi agora; ficam os valores de 18/11.
- Consenso: jogo 10 = 56,4 / 24,7 / 18,9; jogo 11 = 43,4 / 26,2 / 30,4. Pelo protocolo v1, a notícia não mexe na probabilidade: o movimento entra pelo mercado.

## Quinta 19/11, fim da rodada: placares finais confirmados
- Vasco 2 x 1 Internacional (ESPN: "Vasco vence e empurra Inter de volta para a zona de rebaixamento").
- São Paulo 0 x 1 Fluminense (ESPN, placar final; gol de Hércules aos 32').
- Vitória 2 x 1 Bragantino (Fox Sports).
- Para o 1284: Fluminense (jogo 10) chega de vitória fora; Bragantino (jogo 11) de derrota; Vasco de três vitórias seguidas. Sem efeito na probabilidade (protocolo v1); o Kalshi das 22h07 já mostrava o movimento.
- **Rotina das 23h50 (19/11):** desfalques e suspensões para Fluminense x Mirassol e Bragantino x Vasco: nada confirmado nas buscas (só um post genérico de Instagram sobre "desfalques" do Bragantino, sem nomes; tratar como dúvida). Kalshi às 23h51 (`dados/odds/kalshi_2026-11-19_2351_BRT.csv`): jogo 10 = 60,9 / 22,3 / 16,8; jogo 11 = 39,7 / 26,0 / 34,4. Mudança < 1 p.p. desde 22h07: consenso e fronteira mantidos.

## Vídeo VOVOTECA TV "Loteca 1284 especial: análises + bolões" (gravado 18/11 18h19, antes dos jogos de quarta)
- Link: https://www.youtube.com/watch?v=w1Wl6MCqGfA (transcrição automática do YouTube, lida inteira em 20/11). **Opinião de analista, não fonte independente** (usa a Bolsa e a enquete que já temos).
- Matriz raiz (secos): 1 X · 2 1 · 3 1 · 4 X · 5 2 · 6 1 · 7 1 · 8 1 · 9 1 · 10 1 · 11 1 · 12 1 · 13 2 · 14 2.
- Duplos sugeridos: 1 (1X), 4 (X2; "se puder, triplo"), 9 (1X), 11 (1X), 12 (1X). Triplo: **jogo 14** (Getafe invicto em casa: 3V 3E). Zebra indicada: **Mirassol** (jogo 10).
- Bolões Vovoteca: A "caça-zebras" 3T+4D em 12 cotas de R$ 97,20; B 2T+6D em 15 cotas de R$ 103,67. Cartões ainda não lidos (imagens não vistas).
- Comparação com o mercado (consenso de 19/11):
  - Mirassol 18,9% = faixa "surpresa" (13–25), não zebra (0–12) pela própria regra do Vovoteca. Sem 2 sinais de evidência.
  - Triplo no 14: o par 2+X já cobre 84,6%; o triplo rende menos P(14) por real que um triplo no 1, no 4 ou no 11 (fronteira).
  - Jogo 1 (X na matriz) e jogo 4 (X) coincidem com o público inflado no empate (enquete 42%/42% vs mercado 28%/31%).
  - Análise gravada antes de Cruzeiro 2x1 Palmeiras e Vasco 2x1 Inter: a parte do jogo 1 e do jogo 11 está desatualizada.
- A checar (dúvida, comentário de leitor no vídeo): "Abel Ferreira jogou a toalha e vai focar nas outras competições" → risco de Palmeiras reserva no jogo 1 (final da Libertadores contra o Estudiantes no 1285). "Um empate já dá o título ao Flamengo": não confirmado.
- Afirmações não conferidas: Real Madrid perdeu do Celta por 2x0 em casa na temporada passada; números do Málaga ("25 pontos, zero vitórias") são incoerentes.

## Escalação do Palmeiras (busca de 20/11, ~00h BRT)
- **Fato (declaração):** Abel Ferreira após Cruzeiro 2x1 Palmeiras (18/11): "Este título está entregue, por isso agora vamos fazer aquilo que for o melhor para o Palmeiras" (Terra / Notícias ao Minuto, 19/11).
- **Fato:** final da Libertadores (Palmeiras x Estudiantes) em 28/11, uma semana depois. Flamengo 79 x 73 Palmeiras; o empate dá o título ao Flamengo (Notícias ao Minuto).
- **Apuração de jornalista, não confirmada pelo clube:** Paulo Massini (BandSports) crava time majoritariamente reserva (Terra, 19/11 14h59; CazéTV repercute "nenhum titular"). Citados como possíveis: Gustavo Gómez, Carlos Miguel, Vitor Roque. "Abel evitou antecipar a escalação." Escalação oficial só ~1h antes do jogo (sábado 16h30).
- **Mercado reagiu:** Polymarket 20/11 00h = Palmeiras 22,5 / X 25,5 / Flamengo 52,5 (vol. US$ 52 mil, spread 1 p.p.), contra 37 / 27 / 31,5 em 17/11. Kalshi sem mercado agora. Clube da Aposta, Bolsa e bet365 (19/11 07h) são anteriores à notícia do Massini.
- Consenso com o Polymarket novo: 34,9 / 27,0 / 38,1, **dispersão de 22 p.p.**: as outras fontes estão velhas. Recoletar odds no sábado de manhã e, se possível, depois da escalação. O triplo no jogo 1 já estava em todas as estruturas, então a P(14) não muda.
- **Rateio:** enquete 1.822 votos = Flamengo 22,3% contra mercado novo ~52%: valor escondido forte no 2 (razão 2,3). Se o Flamengo ganhar, pouca gente da multidão acerta esse jogo. Sinal de rateio, não de probabilidade (protocolo v1).

## Jogo 9 Liverpool x Man. United: o que os sites dizem (20/11 ~01h)
- Mercado: Kalshi 55,0/21,8/23,3; Robinhood 56/24/23; og.com 56/23/23 (todos o mesmo mercado de previsão, não independentes).
- Oddspedia: palpite Liverpool 2x1; comunidade 55% no Liverpool (21 de 38 votos); modelo "Smartbet" 44/25/31 (modelo próprio, não mercado: nossos estudos mostram que modelo perde para o mercado).
- Desfalques (Oddspedia, não conferido em fonte oficial): Liverpool sem Frimpong, Conor Bradley, Leoni, Nallo e **Ekitike**; United sem Ugarte e **Sesko**.
- Forma (Oddspedia): Liverpool V E D D V (perdeu 2x3 do Fenerbahçe em casa e 0x1 do Arsenal); United D D D V E.
- H2H: o United venceu os 2 últimos (3x2 em mai/2026; 2x1 em Anfield em out/2025). 21 jogos em 9 anos: 8 Liverpool, 6 empates, 7 United.
- ESPN: o United fechou com Pochettino por 2 anos (técnico novo).
- Leitura: nada que o mercado não tenha; o H2H é amostra pequena. Mantém par-moeda X x 2 (22,2 x 22,7).

## Jogo 12 Osasuna x Málaga: o que os sites dizem (20/11 ~01h)
- Mercado: Kalshi 53,5/25,8/20,7; Robinhood 54/26/20 (mesmo tipo de mercado). Docsports: Osasuna −182, Málaga +150.
- The Stats Zone (19/11): palpite **1X e menos de 3,5 gols**. Málaga lanterna, 0V 5E 7D (5 pontos, 6 da salvação), perdeu 2x1 do Racing na última. Osasuna: técnico Jagoba Arrasate; derrotas seguidas e depois 1x1 com o Athletic. (Corrige o vídeo do Vovô: o Málaga tem 5 pontos, não 25.)
- Desfalques (Stats Zone): Osasuna sem Aitor Fernández (goleiro), Bretones e Del Castillo; dúvidas Herrando, Diego Rico, Aimar Oroz. Málaga sem Rafita, Aznou (suspenso), Lobete e Ochoa; dúvidas Murillo, Puga, Juan Cruz.
- Modelos (opinião): Dimers 54,5% Osasuna, placar mais provável 1x1; Forebet (só o trecho da busca, site não acessado) 1x1.
- Leitura: o X é o 2º resultado com folga (26,0 x 20,5): o duplo 1X segue a regra. Sem sinal de zebra.

## Jogo 13 Atalanta x Inter: o que os sites dizem (20/11 ~01h)
- Mercado: Kalshi 18,5/20,0/61,5; Robinhood Atalanta 18¢. Fox Sports (casa US): Inter −167, Atalanta +359.
- Forebet (só o trecho da busca): Inter 57%.
- Fox Sports (página do jogo, atualizada 18/11): Atalanta 12ª; últimos 5 = V 1x0 Monza, E 1x1 Kairat, D 0x3 Parma, E 2x2 Fiorentina, E 4x4 Frosinone. Inter 2ª; V 2x0 Como, V 3x0 Feyenoord, D 1x3 Milan, V 2x0 Venezia, V 2x1 Fiorentina. Manchete: "Inter depende de Lautaro Martínez".
- **Akanji (zagueiro da Inter) voltou antes da seleção suíça com "pequenos problemas físicos"** (Fox Sports). Dúvida para domingo.
- **Calendário:** Inter x Stuttgart pela Champions em 25/11 (quarta seguinte) → risco de rotação parcial. Não confirmado.
- Descartadas por serem antigas: Sports Mole (dez/2025) e Yahoo (mar/2025), que apareceram na busca como se fossem deste jogo.
- Leitura: favorito claro, Atalanta irregular (1 vitória nos últimos 5). Par-moeda 1 x X (19,0 x 20,7): se for duplo, 2X. Sem sinal de zebra.

## Jogo 14 Getafe x Atlético de Madrid: o que os sites dizem (20/11 ~01h)
- Mercado: Kalshi 15,4/22,4/62,2; Transfermarkt cita Atlético a 1,66 (1win).
- The Stats Zone (19/11): palpite **Atlético vence e menos de 3,5 gols**. Getafe sem Gudelj, Uche e Juanmi; o Atlético sem Lookman, com Romero e Marc Pubill em dúvida. O Getafe marcou só 8 gols em 12 jogos; o Atlético é 3º, a 5 pontos do Barça, e vinha de 7 vitórias seguidas antes de perder para o Barça.
- Simulação OddAlerts (modelo, 100 mil simulações): 19,4/25,5/55,2; placar mais provável 0x1 (13%), depois 1x1 (12%) e 0x2 (11%). Statz.ai (modelo): 0x1 mais provável (14%).
- Vídeo (YouTube, só o título): "Atlético com muitos desfalques; Getafe briga contra o rebaixamento".
- Getafe invicto em casa (3V 3E, segundo o Vovô): nenhuma fonte desta coleta confirma nem desmente.
- Leitura: o favorito está bem sustentado; o empate é o 2º resultado (22,4 x 15,4). Os modelos dão ao X um pouco mais que o mercado, mas modelo não é critério (Dixon-Coles perdeu para o mercado). Sem zebra com evidência.

## Jogo 4 Atlético-MG x Boca (final da Sul-Americana, jogo único em Barranquilla): o que os sites dizem (20/11 ~01h)
- **Fato (UOL, 17/11):** o Galo não vence há 7 jogos (5 derrotas e 2 empates; o último foi 0x0 com o Mirassol). Vai à final "pressionado".
- **Fato (ge, 18/11):** o Galo viajou com o **elenco completo** para a Colômbia na quarta. Gazeta divulgou a lista de relacionados.
- **Horário divergente:** ge diz 18h30, Gazeta e UOL dizem 19h30 (de Brasília). Nos dois casos é depois do prazo da Loteca (15h).
- **Regra da Loteca:** vale o placar de 90 min + acréscimos. Se a final for para prorrogação ou pênaltis, o resultado na Loteca é **X**. Isso explica parte do empate alto no mercado (30,6%) e na multidão (41,7%).
- Contexto do vídeo do Vovô: o Boca vem de uma série invicta (não conferido).
- Consenso: 27,0 / 30,6 / 42,5. Três vias equilibradas, sem resultado acima de 43%: triplo natural. Mantido em todas as estruturas.

## Visita 2026-11-20 18:48 (BRT), rotina diária
- Posts recentes: continua o de 17/11 ("Loteca 1284: Prognósticos-Matriz / Bolões oficiais / 1285 Programação"), agora com 127 comentários (eram ~90 em 19/11). Nenhum post novo em 19 ou 20/11.
- Prazo e prêmio do 1284 não aparecem em texto na página inicial (prazo segue 21/11 15h, confirmado antes).
- Sem novidades relevantes para as fichas. Nenhum aviso ao João.

## Sexta 20/11, 20h14 (BRT): odds novas e escalações prováveis
- **Kalshi e Polymarket atualizados** (dados/odds/kalshi_2026-11-20_2014_BRT.csv e _2015). Jogo 1 agora também no Kalshi: Palmeiras 22,4 / X 24,9 / Flamengo 52,6 (Polymarket 22,5/26,5/51,5). Os dois mercados de previsão concordam.
- Consenso (5 fontes): jogo 1 = 31,6 / 26,6 / 41,8. Dispersão de 22 p.p. porque bet365 (19/11 07h), Clube da Aposta e Bolsa são anteriores à notícia do time reserva. Os mercados de previsão (atualizados) dão Flamengo ~52%.
- Outros movimentos (consenso): jogo 9 Liverpool 55,1 → 56,2; jogo 11 Bragantino 43,4 → 41,8; jogo 3 Bahia 68,4 → 66,5; jogo 10 Flu 56,4 → 57,3.
- Jogo 2 (Athletico x Remo) e jogo 4 (Galo x Boca) sem mercado no Kalshi agora.
- **Escalações prováveis (Flashscore, 20/11 08h):**
  - Palmeiras: Carlos Miguel; Giay, Gustavo Gómez, Bruno Fuchs; Lucas Benedetti, Marlon Freitas, Lucas Evangelista, Andreas Pereira, Allan Gabriel; Vitor Roque, Flaco López. Fora: Barboza (suspenso), Jefté, Piquerez e Murilo (lesionados). "Pode escalar um grande número de reservas." Paulinho também é dúvida (ge, 20/11).
  - Flamengo: Rossi; Varela, Danilo, Léo Ortiz, Alex Sandro; Jorginho, Saúl; Carrascal, Arrascaeta, Samuel Lino; Pedro. Fora: **Pulgar e Léo Pereira (suspensos)**. De la Cruz poupado (só post de Instagram; dúvida).
- Notícia de bastidor (Facebook, dúvida): torcedores do Palmeiras devolvendo ingressos depois das falas de Abel e Leila.
- Fronteira: 1D+3T R$ 108 = 1,24% · 4T R$ 162 = 1,56% · 1D+4T R$ 324 = 2,22% (agora 1T 4T 10D 11T 12T) · 5T R$ 486 = 2,77%.

## Sexta 20/11, ~21h (BRT): odds de casas para os jogos 1, 2 e 4
- Arena do AZ (bet365): a página não mudou desde 19/11 07h (modificada 19/11 10h21, mesma imagem).
- **Jogo 1:** 1xBet e 1win 4,09 / 3,74 / 1,89; Paripesa 3,80 / 3,60 / 1,85 (Futbol24, 20/11). Futbol24 sugere Flamengo a 2,07.
- **Jogo 2:** FanDuel Athletico −230 / empate +360 / Remo +500 (= 1,43 / 4,60 / 6,00). Statz.ai (modelo) 58/25/17.
- **Jogo 4:** Stake 3,65 / 3,00 / 2,25 (Futbolred); BetMines 3,50 / 3,10 / 2,25. Kalshi de campeão: Boca 58%, Galo 44% (inclui prorrogação e pênaltis; não é o mercado dos 90 min).
- **Decisão de método (reversível):** no jogo 1 saem do consenso as três fontes anteriores à notícia do Palmeiras reserva (Clube da Aposta 16/11, Bolsa 17/11, bet365 19/11 07h). Ficam Kalshi, Polymarket e 1xBet, todos de 20/11. Jogo 1 = **22,7 / 25,6 / 51,8**, dispersão de 1,4 p.p. (era 22).
- Fronteira: 3T R$ 54 = 0,84% · 1D+3T R$ 108 = 1,25% · 4T R$ 162 = 1,58% · 1D+4T R$ 324 = 2,24% · 5T R$ 486 = 2,80%.

## Visita 2026-11-21 18:47 (BRT), rotina diária
- Post novo: "Loteca 1284: Placar-Rateio / 1285: Programação" (21/11, 62 comentários): https://vovoteca.com/2026/11/21/loteca-1284placar-rateio-1285programacao/ (não aberto nesta visita).
- O post de 17/11 chegou a 169 comentários.
- Prazo (21/11 15h) já passou; cartões do João e do Claude registrados antes. Sem aviso ao João (a regra da rotina é avisar só antes do prazo). Placar e rateio ficam para a apuração.

## Sábado 21/11, 21h34 (BRT): resultados parciais
- Jogo 1 Palmeiras **1x1** Flamengo → **X** (ge). Flamengo campeão brasileiro.
- Jogo 3 Bahia **0x1** Coritiba → **2** (placardefutebol, encerrado; gol de Breno Lopes).
- Jogo 4 Atlético-MG **0x2** Boca (Ascacíbar 16', Merentiel 48'; placardefutebol, encerrado) → **2**. Boca campeão.
- Jogo 6 Real Madrid **2x1** Celta → **1** (UOL; virada com Vini Jr. saindo do banco).
- Jogo 5 Chapecoense x Cruzeiro: em andamento (0x0 aos 32').
- Vovô (comentário 19h43, antes do jogo 4): 33.979 apostas vivas após 3 jogos; previsão de 294 com 14 se os favoritos confirmarem.
- Cartões: João errou o jogo 1 (Flamengo seco); Claude errou o jogo 3 (Bahia seco). Os dois com no máximo 13.

## Sábado 21/11, ~21h50: jogo 5 e a questão do "Cruzeiro reserva" (alerta do João)
- Intervalo: Chapecoense 0x0 Cruzeiro. Escalação do Cruzeiro (placardefutebol): Otávio; Fagner, Fabrício Bruno, Jonathan Jesus, Gabriel Rojas; Zé Lucas, Matheus Henrique, Matheus Pereira; Marquinhos, Bruno Rodrigues, Neyser Villarreal. A "provável" publicada de manhã (Instagram) era quase igual. Não consegui confirmar quantos são reservas: não há fonte primária nesta coleta.
- **Falha de processo (nossa):** não fizemos a checagem de escalação e rotação dos jogos brasileiros de sábado (2, 3, 5). Eu tinha deixado "os brasileiros para sábado com as escalações" e não fiz antes do prazo. O Bahia (jogo 3) também caiu.
- Último mercado registrado do jogo 5: Kalshi 20/11 20h14 = 14,0 / 19,0 / 66,9. Não temos a cotação de fechamento para saber se o mercado precificou uma rotação.
- Aprendizado para a revisão: checklist de escalação e rotação de **todos** os jogos de sábado na manhã do prazo, com uma última coleta de odds depois disso.

## Domingo 22/11, manhã: resultados confirmados
- Jogo 5 Chapecoense **1x2** Cruzeiro → **2** (placardefutebol, encerrado; gols de Matheus Pereira, Kauan Faria e Wesley). Os dois cartões tinham 2: acerto.
- Jogo 7 Juventus **4x0** Venezia → **1** (placardefutebol, encerrado).
- Jogo 8 Barcelona **3x2** Villarreal → **1** (virada depois de 0x2 aos 6'; gols de Gerard Martín 56', Fermín 60', contra de Pau Navarro 66'). A fonte (AS) mostrava 3x2 aos 92' com 5 min de acréscimo e o placardefutebol 3x2 aos 94': vitória do Barça confirmada pelo João (22/11).
- Lançados por você na aba Ao vivo: 5 = 2, 7 = 1, 8 = 1.

## Domingo 22/11, ~13h35 (BRT): chance de 13 e números oficiais da Caixa
- **API da Caixa (concurso 1283 apurado, "proximo 1284"):** arrecadação do 1283 = **R$ 1.529.270**; **acumulado do concurso especial = R$ 1.770.814,43**; estimativa do 1284 = R$ 3.500.000. O R$ 1.446.211 que usei na fronteira vinha do pedido da rotina e **estava errado**; o oficial é R$ 1.770.814,43. A arrecadação do 1284 (rotina: R$ 5 mi) segue não oficial; histórico recente 1,0 a 3,4 mi.
- **VovoPrevisões (post de 21/11, atualizado 22/11 12h10 BRT):** 7 jogos finalizados, 4.806 apostas vivas; se as colunas mais apostadas se confirmarem nos jogos finais: **189 apostas com 14** e **8.015 com 13**.
- Jogo 9 Liverpool x United em andamento (0x0 aos 4'). Resto pendente.
- Cartões João e Claude: cada um com 1 erro (jogos 1 e 3) → 13 só se os 7 jogos restantes baterem: P = 63,7% × 57,3% × 60,6% × 61,3% ≈ 13,6% (jogos 9, 11, 12 cobertos por triplo). Cada cartão gera 1 aposta com 13 pontos.
- Prêmio de 13: faixa de 13 = 5,5% da arrecadação (10% de 55%) dividida pelas apostas com 13. Com 8.015 apostas: R$ 13,7 (arrecadação 2 mi), 20,6 (3 mi), 27,4 (4 mi), 34,3 (5 mi). Sem acertador de 14, a faixa de 14 vai para os de 13 (especial).

## Domingo 22/11, ~14h50: jogo 12
- Osasuna **1x0** Málaga → **1** (placardefutebol, encerrado; gol de Budimir aos 20'). Triplo nos dois cartões: acerto.

## Domingo 22/11, 18h01: jogos 2 e 9 fechados; 13 e 14 em andamento
- Jogo 9 Liverpool **4x0** Man. United → **1** (triplo: acerto). Jogo 2 Athletico-PR **4x2** Remo → **1** (seco dos dois cartões: acerto).
- Em andamento (placardefutebol, ~18h): Atalanta 1x3 Inter (57'); Getafe 0x2 Atlético de Madrid (intervalo). Pendentes: Fluminense x Mirassol (18h30) e Bragantino x Vasco (19h30).
- Aviso: no volante os jogos 10 e 11 aparecem com resultado "X" e placar 0x0 antes de começar. Parece projeção da aba Ao vivo, não resultado. Conferir antes da apuração.

## Domingo 22/11, ~19h: jogo 13 e fim do 13 pontos
- Jogo 13 Atalanta **4x4** Inter → **X** (placardefutebol, 96': Inter 1x3 aos 57' e o 4x4 saiu com gols de De Ketelaere 80' e Kessié de pênalti 91'). Os dois cartões tinham 2 seco: erro.
- **João e Claude com no máximo 12 pontos.** Sem prêmio para nenhum dos dois. Faltam só os jogos 10, 11 e 14 para fechar a contagem de acertos.
- Probabilidade do X no jogo 13 pelo mercado: 20,8% (o 3º resultado mais provável do jogo).

## Domingo 22/11, ~20h: jogos 10 e 14 fechados; só falta o 11
- Jogo 10 Fluminense **1x0** Mirassol → **1** (placardefutebol, encerrado). Seco dos dois cartões: acerto.
- Jogo 14 Getafe **0x3** Atlético de Madrid → **2** (encerrado). Seco dos dois cartões: acerto.
- Jogo 11 Bragantino x Vasco: 0x0 aos 47' do 1º tempo (triplo nos dois cartões: acerto de qualquer jeito). No volante o jogo 11 está com resultado "X" provisório: ajustar ao placar final.
- **Fechamento:** com 1, 2, 3, 4... os dois cartões fecham com **12 acertos** (João erra o 1 e o 13; Claude erra o 3 e o 13).

## Domingo 22/11, noite: VovoPrevisões final (14 jogos finalizados), colado pelo João
- **14 acertos: entre 59 e 73 apostas** (o Vovô avisa: "concurso sem zebras torna as previsões imprecisas"). **13 acertos: mais de 2.500 apostas** ("prêmio simbólico").
- Projeção anterior (22/11 12h10, 7 jogos fechados): 189 com 14 e 8.015 com 13. A final caiu bastante depois do 4x4 da Atalanta, do Bragantino e do Coritiba.
- Previsão matemática, não oficial. Guardada para a métrica 2 do protocolo v1 (erro em log do número de apostas com 14: previsto antes x real). A projeção de 12h10 foi feita com 7 jogos fechados, então não vale como previsão pré-jogo.
- Conta grosseira: com 59 a 73 apostas com 14, a faixa de 14 (estimativa R$ 3,5 milhões) renderia algo perto de R$ 48 mil a R$ 59 mil por aposta antes do IR. Nós ficamos com 12: sem prêmio.

## Domingo 22/11, 22h: leitura dos comentários do post de 21/11 (página 6) e imagens
- **Fatos do autor (Vovô), 21h52-21h56:** o rateio sai segunda 23/11 às 8h; o 1285 abre segunda 8h30 com "semana completa" para registro; ele postou 4 cartões de 14 acertos e só o dele com 13.
- **Grade oficial do 1285 (imagem `1285-GRADE-2.png`, lida):** registro "segunda 23/11, 8h30, até **15h de sáb 28/11**"; horários dos jogos iguais aos que usei; observação: "concursos especiais não acumulam na faixa de 14, passa para 13". **Prazo do 1285 = sábado 28/11, 15h** (fonte Vovoteca; confirmar no app).
- **Cartões com 14 (imagens `1284-14p-*.png`, lidas):** bolão de lotérica com 6 triplos (729 combinações, cota 2/50); bolão com 6 ou mais triplos em 20 cotas (cota R$ 72,90 + tarifa R$ 25,50 = R$ 98,40); bolão de 8 triplos da Princesa da Sorte; e um "jogo individual" de leitor. Todos exploram muitos triplos (6 a 8). Tarifa de serviço dos bolões: cerca de 35% sobre a cota.
- **Opiniões de leitores (sem nomes):** muitos 13 pontos derrubados por Bahia, Inter e Mirassol; um leitor diz ter feito 14 com 7 duplos em aposta individual (não verificado); palpites de ganhadores: 60, 92-101, 205 (14) e ~900 (13). A projeção final do Vovô foi de 59-73 com 14.
- Pontos para o 1285: o Vovô alerta para "equipes envolvidas na pré-loteca" (no sentido da rodada que mexe com rotação). Não é fato verificável.

## Segunda 23/11, 16h52: rateio oficial do 1284 (API da Caixa, apurado em 23/11)
- 14 acertos: **111 apostas, R$ 35.941,35**; 13 acertos: **5.810 apostas, R$ 60,61**; arrecadação **R$ 6.403.104**. Próximo (1285): estimativa R$ 1.000.000; acumulado do especial zerado.
- Vovô previra 59-73 com 14 e >2.500 com 13: subestimou. Cartões: João e Claude 12 (sem prêmio); bolão A do Vovô 13 (2 x R$ 60,61 = R$ 121,22).
