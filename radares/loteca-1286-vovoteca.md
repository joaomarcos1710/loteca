# Loteca 1286 MS (meio de semana): radar

## 29/11/2026 01h (BRT): grade e primeira rodada de preparação
**Fato (informativo VovoTeca, 29/11):** concurso 1286 MS, "a 60ª do ano dourado 2026", **registros de segunda 30/11 até as 14h de quarta 02/12** (a grade traz asterisco: confirmar no app; o primeiro jogo é às 15h). Todos os jogos na quarta 02/12 (horário de Brasília):

| Jogo | Partida | Competição | Hora |
|---|---|---|---|
| 1 | Barcelona x Atlético de Madrid | LaLiga, 23ª | 17h45 |
| 2 | Real Sociedad x Real Madrid | LaLiga, 23ª | 15h |
| 3 | Brentford x Arsenal | Premier, 13ª | 17h15 |
| 4 | Newcastle x Manchester United | Premier, 13ª | 17h15 |
| 5 | Chelsea x Crystal Palace | Premier, 13ª | 16h30 |
| 6 | Liverpool x Sunderland | Premier, 13ª | 16h30 |
| 7 | Manchester City x Leeds | Premier, 13ª | 16h30 |
| 8 | Athletico-PR x São Paulo | Brasileirão, 38ª | 21h30 |
| 9 | Cruzeiro x Internacional | Brasileirão, 38ª | 21h30 |
| 10 | Grêmio x Mirassol | Brasileirão, 38ª | 21h30 |
| 11 | Bragantino x Fluminense | Brasileirão, 38ª | 21h30 |
| 12 | Remo x Corinthians | Brasileirão, 38ª | 21h30 |
| 13 | Santos x Botafogo | Brasileirão, 38ª | 21h30 |
| 14 | Vasco x Vitória | Brasileirão, 38ª | 21h30 |

**Não confirmado:** prêmio estimado, se o concurso é regular ou especial, e o prazo exato (a API pública da Caixa não respondeu nesta consulta).

**Odds (Kalshi 29/11 01h BRT; `scripts/loteca_1286.py`, `dados/odds/kalshi_2026-11-29_0100_BRT.csv`), 1 / X / 2 sem margem:** 1 Barcelona 70,2/16,2/13,6 · 2 R. Sociedad 15,6/17,6/66,8 · 3 Brentford 23,4/25,4/51,2 · 4 Newcastle 41,7/24,6/33,7 · 5 Chelsea 59,6/21,2/19,2 · 6 Liverpool 68,5/19,2/12,3 · 7 City 58,0/22,5/19,5 · 8 Athletico 39,6/32,2/28,3 (**spread 46 p.p.**) · 9 Cruzeiro 61,1/24,4/14,6 (**spread 25,5 p.p.**) · 10 Grêmio 39,7/27,6/32,7 (7,5) · 11 Bragantino 46,3/26,5/27,2 (11) · 12 Remo 25,8/24,4/49,9 (8) · 13 Santos 51,1/24,6/24,3 (10) · 14 Vasco 69,3/19,1/11,6 (11). Os 7 jogos brasileiros têm preço pouco confiável. Fonte única até agora (dispersão não medida).

**Fronteira preliminar (`fronteira.py 1286`, sem prêmio estimado):** grade bem mais concentrada que a do 1285 (vários favoritos de 58% a 70%). P(14) a cada R$ 100: 3T (R$ 54) 0,284% · 4T (R$ 162) 0,569% · 3D+3T (R$ 432) 1,006% · 5T (R$ 486) 1,229%, contra ≈ 0,09% a 0,16% no 1285. Estruturas dominadas: 5D, 6D, 5D+1T, 7D, 6D+1T, 8D, 5D+2T. **Cuidado:** grade com muitos favoritos concentra a multidão; muita gente fará 14 e o prêmio por ganhador cai. P(14) alta não é prêmio alto (ver `vivas.py` e a aba Rateio quando houver enquete).

## Plano até o prazo (cronograma)
- **Seg 30/11:** confirmar na Caixa/app: prazo, regra (regular ou especial) e prêmio estimado. Recoletar Kalshi e Polymarket; ler a Bolsa do Vovô (`1286-BOLSA.png`) e a enquete.
- **Ter 01/12:** checklist de escalação e rotação dos 14 (Exa; fatos datados), **última rodada do Brasileirão com rebaixamento e Libertadores em jogo** (Inter, Corinthians, Grêmio, Mirassol, Botafogo; Bahia e Atlético-MG; Vasco) e Premier/LaLiga no meio da semana (rotação). Rodar a fronteira com prêmio e enquete.
- **Ter 01/12 à noite:** **gravar, antes do corte, a previsão de ganhadores e de arrecadação** (protocolo v1, métrica 2) **e o meu cartão** (aposta principal, dentro do teto de R$ 600, não dominada). Falha do 1285: a previsão não foi gravada a tempo.
- **Qua 02/12 de manhã:** última coleta de odds, relacionados, cotação de fechamento; o João escolhe a estrutura com a fronteira; prazo 14h.

## Pendências do 1285 (a fechar antes do 1286)
Terminar os jogos de domingo (4 a 14), apurar (resultados, cartões, prêmio), gravar o rateio oficial na aba (segunda, quando a Caixa publicar), `banco.registrar_resultados` e `registrar_cartao`, `apuracoes/loteca-1285-apuracao.md`, placar da disputa (João × Claude × Vovô), `loteca_1285.py --registrar`, e ler o bolão oficial do Vovô.

## 30/11/2026 — programação confirmada (ValorFinal, versão da Caixa chegada em 27/11 17h31)
- Apostas até **quarta 02/12, 14h**; jogos quarta 02/12; prêmio estimado Caixa **R$ 1.000.000** (mesmo valor padrão do 1285, que não prova acúmulo real).
- Grade confere com a que está em `scripts/loteca_1286.py`: Barcelona x Atlético, R. Sociedad x R. Madrid, Brentford x Arsenal, Newcastle x Man Utd, Chelsea x C. Palace, Liverpool x Sunderland, City x Leeds, Athletico x São Paulo, Cruzeiro x Inter, Grêmio x Mirassol, Bragantino x Fluminense, Remo x Corinthians, Santos x Botafogo, Vasco x Vitória.
- Regra: concurso regular (Vovô); o regulamento da Caixa só trata como especial quando ela comunica.

## 30/11/2026 — imagem "SE" (cenários do rebaixamento, 2 vagas; origem/horário da arte não identificados, enviada pelo João)
Jogos da 38ª rodada que decidem quem cai: **Grêmio x Mirassol (jogo 10), Cruzeiro x Inter (jogo 9), Santos x Botafogo (jogo 13)**.
- **Grêmio:** empatar ou perder = cai, em todos os cenários da tabela. Ganhando, ainda pode cair por saldo se Inter e Botafogo também ganharem.
- **Inter:** se não ganhar (e o Grêmio ganhar), cai ou fica refém do Botafogo; ganhando, só cai pela combinação com saldo.
- **Botafogo:** perder ou empatar o deixa em risco; ganhar e Inter ganhar o salva só se o Grêmio não ganhar por saldo melhor.
- **Mirassol:** só cai se Grêmio, Inter e Botafogo ganharem (e saldo); empatar ou ganhar basicamente o salva.
- Contexto de motivação para o checklist de escalação (não altera probabilidade; mercado já embute). Jogos simultâneos a confirmar (tag `rodada-final;simultaneos-21h30`).

## 30/11/2026 07h22 BRT — coleta de odds e classificação
- Kalshi (07h22) e Polymarket (~07h30, via slug `<liga>-<times>-2026-12-02`; jogo 8 sem mercado) em `scripts/loteca_1286.py`. **Substitui** o Kalshi de 29/11 (mercados do Brasileirão ainda sem liquidez: jogos 8 e 9 tinham spread 25–46 p.p.). Agora spreads ≤3 p.p.
- Kalshi e Polymarket concordam em até 2 p.p. em todos os jogos: provável mesma liquidez de fundo, **não contar como duas fontes independentes**. Faltam Bolsa Vovoteca e enquete (saem a partir de terça).
- Classificação 38ª rodada (futebolstats/FM101/ge, 30/11): Mirassol e Corinthians 44 (SG -7 e 0, 11 V), Botafogo 43 (-12), Inter 41 (-7), Grêmio 41 (-9). Os 10 jogos da rodada: quarta 02/12 21h30. UFMG: risco de queda Inter 88,8%, Grêmio 66,4%, Botafogo 35,2%, Mirassol 9,5%, Corinthians 0,03%. Remo e Chapecoense já rebaixados. Flamengo campeão.
- Jogo 12 (Remo x Corinthians): Corinthians com 44 pontos só cai com derrota e resultados absurdos; Remo já rebaixado. Jogo 8 (Athletico x São Paulo) e 11/14 sem pressão de rebaixamento.

## 30/11/2026 — VovoEnquete 1286 (print do João, n=1003; snapshot cedo, tende a mudar até o corte)
Gravada em `ENQUETES` de `loteca_1286.py`. Sinais contra o consenso Kalshi+Polymarket (regra: inflado = multidão > mercado +10 p.p.; escondido = mercado ≥15% e Lev ≥1,25 ou Δ ≥8 p.p.; os dois contam como um sinal só):
- **Jogo 9 Cruzeiro x Inter:** multidão 69/16/15 contra mercado 40/26/34. 1 inflado +29, 2 escondido (Δ19).
- **Jogo 13 Santos x Botafogo:** multidão 73/19/8 contra mercado 52/24/24. 1 inflado +21, 2 escondido (Δ16).
- **Jogo 10 Grêmio x Mirassol:** multidão 67/25/8 contra mercado 51/26/24. 1 inflado +16, 2 escondido (Δ16).
- Jogos 5 e 7 (Chelsea, City): 1 inflado (+18, +22), visitante escondido, mas só 18% e 20% de chance de mercado, não é zebra.
- Jogo 3 Brentford x Arsenal: multidão 2 inflado +18 (68 vs 51).
- Jogos 1, 2, 11, 14 sem sinal. Sinais de rateio, não zebra; zebra continua exigindo 2 dos 4 sinais.

## 30/11/2026 — vídeo "Bancada da Loteca" 1286 (youtu.be/fAJYUoAYHG4; transcrição automática lida inteira)
Opinião de analista, não fonte de probabilidade. Legenda automática: números podem estar errados.
- **1285 (não oficial):** dizem que a projeção Vovoteca indicou 0 ganhadores de 14 e 0–1 de 13, e depois "confirmado, acumulou para 14 e para 13". Rateio da Caixa ainda não publicado: **não confirmado**.
- **Prêmio do 1286:** a legenda traz "mais de R$ 25 milhões" e "acima de R milhões" (provável 2,5 milhões; ilegível). Caixa publicou estimativa de R$ 1.000.000 antes da apuração. **Confirmar no app/Caixa.**
- Bolão da Bancada: 2 triplos + 6 duplos (cartão não lido; imagem `1286-bancada*.png` pendente).
- Rotação/poupança citada como hipótese (sem fonte, checar na terça): São Paulo (jogo 8, sem objetivo, "pode mesclar"), Cruzeiro (jogo 9, vaga garantida), Fluminense (jogo 11, vaga garantida), Remo (jogo 12, rebaixado).
- Palpites deles: jogo 9 "mais chance do Inter que do Cruzeiro" (mercado diz o contrário: 40/26/34); jogo 10 "Grêmio tem tudo para vencer"; jogo 11 "1X"; jogo 3 candidato a triplo; jogo 4 duplo; jogo 14 "difícil ir seco".
- Objetivos citados (conferir): Athletico quer vaga direta na Libertadores; Santos precisa de empate/vitória para pré-Libertadores; Bragantino precisa vencer; Vitória se salva com empate (dizem saldo -12; tabela mostra -13).

## 30/11/2026 ~20h — programação oficial no portal da Caixa (foto do João)
- **Período de apostas: 30/11 até as 14h de 02/12/2026.** Jogos todos na quarta 02/12. Grade idêntica à de `loteca_1286.py` (14 de 14 conferidos).
- Mesmo portal: estimativa R$ 2.500.000, acumulado R$ 1.405.331,62.

## 30/11/2026 17h01 BRT — 2ª coleta do dia (Kalshi + Polymarket)
Movimento em ~10 h (Kalshi, p.p. no mandante): **jogo 11 Bragantino +8,0** (45,9 → 53,9; Fluminense 27,8 → 21,7), jogo 10 Grêmio +3,9 (50,5 → 54,4), jogo 13 Santos +2,6, jogo 8 Athletico +2,1, jogo 14 Vasco +1,9, jogo 12 Corinthians +1,8. Europa parada (≤1,6). Polymarket acompanha (jogo 11: 44,5 → 53,5).
- Leitura: dinheiro entrando contra os times "sem objetivo" (Fluminense, São Paulo) e a favor de quem precisa. Jogo 11 passa de "equilibrado" a favorito; movimento ≥3 p.p. = sinal de notícia a checar (rotação do Fluminense?). Não confirmado.
- Polymarket: volume baixo nos jogos 8 (US$ 17) e 14 (US$ 100).
- Fronteira (arrec. R$ 2,84 mi, acum. R$ 1,405 mi): 5T (3,4,9,10,11) R$ 486 P14 1,68%; 4T (3,4,9,10) R$ 162 P14 0,91%; 1D+3T R$ 108 0,71%.

## 30/11/2026 fim da tarde — notícias dos jogos 12, 13 e 14 (agente de coleta; fatos com veículo, hora e link na fonte original)
Só leitura. Agregadores automáticos (PredictLix, FotMob, Terfaro, GolMates) descartados: listas incoerentes entre si.

**Jogo 12 Remo x Corinthians**
- Remo: Tchamba e Edson Fernando suspensos (3º amarelo); Matheus Felipe fora. Voltam Marllon e Jajá. Remo já na 19ª, sem mudança possível de posição. (Itatiaia, 30/11 15h07)
- Corinthians: sem suspensos. Fora Gabriel Paulista, Labyad e Kayke (DM). Dúvida: Memphis (coxa, saiu no 1º tempo contra o Grêmio, será reavaliado). (ge 29/11 19h50; Sou Timão 30/11 09h43)
- Seedorf, coletiva 29/11: "Meu foco agora é o Remo"; "não é clima de festa"; quer pontuar para a Sul-Americana. (ge 29/11 21h57)
- **Hipótese de poupança: sem evidência publicada.** Não há sinal de time reserva. Só existe a dúvida do Memphis.

**Jogo 13 Santos x Botafogo**
- Santos: Escobar suspenso (3º amarelo contra o Vitória). Fora Gabriel Brazão. Deve ficar fora João Alencar (torção no joelho, aguarda exames). Barreal: fontes conflitam (ge 30/11 14h44 diz que treinou e pode reforçar; Itatiaia e Cartola dizem fora). Tratar como dúvida. Neymar: na provável, gripado no jogo de 29/11 mas sem suspensão ou lesão. (ge 30/11; Band 29/11 21h40)
- Botafogo: Marçal suspenso (STJD), clube pediu efeito suspensivo em 30/11, resultado não encontrado. Volta Ferraresi. Fora Jordan Barrera (tornozelo). Não há notícia de novos suspensos da 37ª rodada, mas também não há confirmação explícita. (ge 30/11 16h09; FogãoNet 30/11 16h18; Itatiaia 30/11 14h33)

**Jogo 14 Vasco x Vitória**
- Vasco: voltam Paulo Henrique e Robert Renan. Colidio e Saldivia em dúvida (fontes conflitam; a mais recente, TMC 30/11 16h29 e Terra, mantém dúvida com tendência de jogar). Andrés Gómez e Bruno Duarte preocupam, mas tendência é de relacionados. David fora do resto do campeonato. (Itatiaia 30/11 15h33; TMC; Terra; ge 28/11)
- Vitória: suspensos Ramon e Zé Vitor (3º amarelo contra o Santos). Voltam Emmanuel Martínez e o técnico Rafael Lacerda. (ge BA 30/11 08h00)
- Não confirmado: a conta "empate salva o Vitória" não foi conferida em matéria. Provável escalação do Vitória não publicada.

**Pendências:** Memphis (exame), STJD sobre Marçal, exame de João Alencar, Barreal, Colidio/Saldivia, provável escalação dos três jogos. Coletivas e treinos de 01/12 devem resolver.
Agentes que não rodaram (limite de uso, reset 21h10 UTC): jogos 8–11 e Europa 1–7 e X/Twitter. Refazer depois do reset.

## 01/12 (relógio do container 22h30 BRT) — notícias jogos 8–11 (agente Haiku, fatos com veículo e data)
**Jogo 8 Athletico x São Paulo:** FATO: São Paulo poupa seis titulares, incluindo Calleri, Lucas Moura (restrição médica no sintético), Arboleda, Luciano, Bobadilla e Danielzinho (ge 01/12 16h38; Placar 01/12 21h46). Sem Tolói, Domingos Duarte e Sabino (lesões). Athletico: sem sinal de poupança; Kevin Viveros tem informação conflitante. Mercado foi a 70% Athletico (de 62%), consistente com a notícia.
**Jogo 9 Cruzeiro x Internacional:** FATO: Cruzeiro sem Otávio (3º amarelo) e Jonathan Jesus (expulso). Inter sem Bruno Gomes e Mercado (suspensos); Bernabei com entorse (Sports Mole 01/12). Cruzeiro: força máxima declarada (ge 01/12). Mercado parado (41,5%).
**Jogo 10 Grêmio x Mirassol:** FATO: Mirassol sem Igor Formiga e Lucas Oliveira (suspensos); Negueba lesionado; André Luis dúvida. Grêmio sem Wallace (suspenso); Juan Nardoni fora (lesão na coxa). Sem sinal de poupança. Mercado parado (54,5%).
**Jogo 11 Bragantino x Fluminense:** FATO: Fluminense poupa. Marcão treina dois times e deve usar reservas (ge 01/12 16h15); suspensos Samuel Xavier, Lucho Acosta, Rodrigo Castillo e Riquelme. Bragantino sem Alix Vinícius e Vanderlan (suspensos), Davi Gomes e John Kennedy (lesão). Explica o movimento de +8 p.p. a favor do Bragantino, que o agente de 30/11 não tinha achado. A data do movimento é anterior à notícia, então parte do movimento pode ser de outra causa. Não confirmado.
Ponto de atenção: o agente não achou escalação oficial de nenhum dos 4 jogos (sai ~1h antes).

## 01–02/12 — team news Europa (agente Haiku; fatos de clube ou técnico marcados; demais de imprensa)
- **1 Barça x Atlético:** Barça sem Fermín López (suspenso); Frenkie de Jong fora; Bernal, Bardghji e Espart fora (Flick, 01/12). Balde e Christensen dúvidas, sem começar. Atlético sem Pubill (suspenso), Lookman fora, Sørloth dúvida. Julián Álvarez volta.
- **2 R. Sociedad x Real Madrid:** Sociedad sem Aramburu (suspenso); Herrera fora. Oyarzabal volta. Madrid sem Bellingham (suspenso, recurso pouco provável) e Konaté: conflito (lesão no sóleo, Managing Madrid/Marca, vs suspensão, Flashscore); usada a mais recente com dois veículos, **fora**. Rodrygo, Asencio e Endrick fora. Alexander-Arnold dúvida.
- **3 Brentford x Arsenal:** Brentford sem Igor Thiago (último jogo de suspensão); Callum Wilson fora segundo comunicado do clube (Flashscore diz dúvida). Arsenal: Arteta cumpre suspensão de banco; Saka e Zubimendi fora; Rice dúvida, Arteta "não é certo".
- **4 Newcastle x Man Utd:** Fernández-Pardo e Joelinton fora; Jaouen fora; Steur dúvida (Jaissle). Man Utd sem Maguire (5º amarelo, Pochettino confirmou); Baleba, Šeško e Ugarte fora; Rashford e Mazraoui dúvidas.
- **5 Chelsea x Palace:** Chelsea sem suspensos; João Pedro fora hoje; Lacroix, Reece James, Hato e Gittens fora. Palace sem Disasi (não pode enfrentar o clube de origem), Sarr, Riad e Tomiyasu; Mateta e Pino voltam.
- **6 Liverpool x Sunderland:** Liverpool fora Gakpo, Gravenberch, Bradley, Leoni e Ekitiké (Iraola, 01/12). **Iraola disse que vai dar descanso a jogadores em dezembro** (fato de técnico, sinal de rotação). Sunderland sem Meunier (suspenso); Le Fée, Xhaka, Diarra, Ballard, Mundle e Brobbey fora; Alderete dúvida.
- **7 Man City x Leeds:** City sem suspensos; Semenyo conflito (dúvida ou fora); Cherki liberado, Maresca diz 100%. Leeds sem Bogle (suspenso, Farke); Mateo Joseph fora; Farke decide o time em cima da hora.
- Escalações previstas: opinião, não fonte independente. Não encontrei Sky, Guardian, AS, Mundo Deportivo.

## 02/12 — Vovoteca 1286 (agente Haiku; leitura visual de imagens reduzidas)
- **Bolsa Vovoteca (29/11, mercado europeu):** 1 71/16/13 · 2 15/18/67 · 3 23/26/51 · 4 41/25/34 · 5 61/21/18 · 6 73/16/11 · 7 60/22/18 · 8 60/24/16 · 9 38/26/36 · 10 51/25/24 · 11 44/27/29 · 12 19/25/56 · 13 52/24/24 · 14 66/20/14. Entra na média (decisão do João, 17/11); não é independente (mesmo mercado).
- **Enquete parcial (terça 14h, >2.100 votos):** substitui a de 1.003 em `ENQUETES`.
- **Matriz opinião:** duplos sugeridos 4 (1X), 9 (1-2), 10 (1X), 11 (1X), 12 (X2); triplo 3. Opinião, não fonte.
- **Bolões de terça:** Vovoteca 7D+1T (R$ 86,40); Bancada B 6D+2T (R$ 103,67, cota 3/15, impresso 01/12 14h42; imagem "esgotado" traz cabeçalho de 1285, não confirmado). Mega Loterias e Quina de Ouro: tickets de 30/11 e 01/12.
- **Regra:** concurso regular, com acúmulo; prêmio estimado R$ 2,5 mi (portal da Caixa).
- Limite: leitura visual de imagens reduzidas. Odds de 29/11 (Bolsa) não estão atualizadas.

## 01/12 22h31 BRT (relógio do container; o `date` do sistema estava em UTC) — Vovoteca na tela
- **Relógio confirmado:** última mensagem nos comentários do post é de 01/12 22h02. Corte: **quarta 02/12, 14h BRT**.
- **Enquete parcial terça 14h (>2.100 votos):** gravada no volante e no modelo. Bate com a leitura de imagem do agente (ex.: jogo 6 86/11/3, jogo 12 14/20/66).
- **Previsão de prêmio na arte da enquete: R$ 2.500.000.** Comentário do próprio Vovô: "mais de 2 milhões e meio".
- **Planilha de desempenho casa x fora (mesma base de confrontos):** destaques de força do mandante: Barcelona (1º, casa 86%), Manchester City (72%), Brentford (72%), Cruzeiro (69%). Mandantes fracos: Newcastle (33%), Liverpool (44%), Leeds (44%, visitante 44%). Visitantes com forma: Atlético de Madrid (88%), Real Madrid (71%), Arsenal (72%). Não usado no modelo (não é probabilidade de mercado).
- **Comentário de jogo 8 (leitor):** "Até o momento o 5º garante vaga direto", explicação de por que o Athletico não tem motivo para perder. Opinião de torcedor.
- **Comentário sobre o Cruzeiro (jogo 9):** dono da SAF garante força máxima (Zero Hora); o Vovô tem a mesma leitura. Não contar como fonte independente.
- Volante: `jogos/1286-01..14` atualizados (batch atômico): p1/px/p2 consenso 01/12; m1/mx/m2 enquete parcial terça; fontes Kalshi, Polymarket e Bolsa, com horário e observação.

## 01/12 22h — PREVISÃO E APOSTA PRINCIPAL DO CLAUDE (gravadas antes do corte)
- **Previsão de ganhadores:** premissa de arrecadação R$ 2,84 mi (≈1,42 mi de bilhetes). Bilhete típico escolhe cada jogo conforme a enquete parcial de terça e acerta com a probabilidade do consenso. **E[14] ≈ 36; E[13] ≈ 586.** Ordem de grandeza: 1284 teve 111 com 14 para arrecadação de R$ 6,4 mi. Premissa forte: jogos independentes e multidão correlacionada.
- **Aposta principal do Claude: 4 triplos (jogos 3, 4, 9 e 10), R$ 162, 81 combinações.** Coberturas: 1 · 2 · 1X2 · 1X2 · 1 · 1 · 1 · 1 · 1X2 · 1X2 · 1 · 2 · 1 · 1.
- **Métricas:** P(14) 1,045% (1 em 96); P(≥13) 7,16%; E[#13] 0,145 por cartão. Retorno estimado 86% pela fronteira (grosseiro; pesa a acumulação de R$ 1,41 mi).
- **Por que 4T e não 1D+3T:** 1D+3T tem melhor P(14) por real (0,75 contra 0,64 por R$ 100), mas 4T tem mais P(14) absoluta, mais P(≥13) e mais retorno. Na pontuação da disputa, o duelo (acertos) pesa antes da eficiência, e a chance de acertos é maior no 4T. Decisão registrada aqui e no banco.
- Estruturas dominadas no fronteira (5D, 6D, 7D+1D, 4T+1T) ficam de fora. 5T (R$ 486) tem P(14) maior, mas retorno de 60% e custo 3 vezes maior.
- Gravado: `cartoes/1286-claude` (volante), `dados/cartoes.csv` e `concursos/1286.previsao`, e `loteca_1286.py --registrar` (previsões de jogo).

## 01/12 23h — cartão do João registrado (antes do corte)
- Estrutura: 4 duplos + 2 triplos, 144 combinações, R$ 288. Marcas no volante (`cartoes/1286-joao`): 1 · 2 · 1X2 · 1X · 1 · 1 · 1 · 1 · 1X2 · 1 · 1X · 2 · 1X · 1X.
- P(14) pelo consenso de 01/12 22h30: **0,981%** (uma em 102). P(≥13) ≈ 6,67% (valor do volante).
- Desvio: a estrutura 4D + 2T com a cobertura ótima do modelo tem 1,225%. A diferença vem da cobertura escolhida, não do custo.
- Gravado em `dados/cartoes.csv` e no volante.

## 02/12 ~19h30 BRT — parciais (placares finais da tarde; fontes: ESPN Deportes, Guardian, Flashscore, LaLiga, Sporting News)
Jogos 1–7 encerrados: Barcelona 2x1 Atlético (1) · R. Sociedad 0x4 R. Madrid (2) · Brentford 0x1 Arsenal (2) · Newcastle 2x1 Man Utd (1) · Chelsea 2x1 Palace (1) · Liverpool 2x1 Sunderland (1) · City 2x0 Leeds (1).
Coluna parcial: `1 2 2 1 1 1 1`. João 4D+2T: 7/7. Claude 4T: 7/7. Falta o Brasileirão (jogos 8–14, 21h30).
Chance condicional de 14 pelo consenso de 01/12 (Brasileirão): João 11,3% · Claude 4T 8,0% · 5T 14,6%. P(13 exato) João ≈ 31%.
Obs.: tarde de favoritos; a multidão tende a ter muitas apostas vivas, então o prêmio por acertador de 14 sai bem menor que a previsão feita antes do corte (36 ganhadores).

## 02–03/12 — apuração dos jogos (rateio oficial pendente; sorteio 03/12)
Resultados: 1 Barcelona 2x1 Atlético (1) · 2 R. Sociedad 0x4 R. Madrid (2) · 3 Brentford 1x1 Arsenal (X; gol do Ouattara aos 88') · 4 Newcastle 2x1 Man Utd (1) · 5 Chelsea 2x1 Palace (1) · 6 Liverpool 2x1 Sunderland (1) · 7 City 2x0 Leeds (1) · 8 Athletico 1x1 São Paulo (X) · 9 Cruzeiro 3x2 Inter (1) · 10 Grêmio 1x0 Mirassol (1) · 11 Bragantino 2x1 Fluminense (1) · 12 Remo 0x3 Corinthians (2) · 13 Santos 4x0 Botafogo (1) · 14 Vasco 3x0 Vitória (1).
Coluna: `1 2 X 1 1 1 1 X 1 1 1 2 1 1`. Dois empates (jogos 3 e 8).
- **João 4D+2T (R$ 288): 13 acertos.** Erro só no jogo 8 (seco no Athletico). O triplo no jogo 3 salvou o 14.
- **Claude 4T (R$ 162): 13 acertos.** Mesmo erro. **5T recomendada (R$ 486): 13 acertos**, mesmo erro.
- Erro em seco = 1 combinação de 13 por cartão. Prêmio de 13 em concurso regular ≈ pequeno (R$ 60 nos últimos); confirmar no rateio.
- **Correção:** na tarde de 02/12 eu tratei Brentford 0x1 Arsenal (88') como final. O jogo terminou 1x1. O cartão do João cobria com triplo. O "7/7 hits" que informei estava errado: eram 6/7 antes do jogo 8, com o jogo 3 salvo pelo triplo.

## 02/12 23h–23h37 BRT — comentários do post do Vovô (leitores; opinião, não fonte)
- Vários leitores relatam 13 pontos ("confirmei meus 13", "não aguento mais 13 pontos, nem vai pagar o valor apostado"). Sugere muitas apostas com 13 e possivelmente poucas ou nenhuma com 14, mas **não confirmado**: rateio oficial ainda não publicado nas fontes consultadas (apuração em 03/12, quinta; fonte avulsa falava em 07/12, conflito sem confirmação).
- Jogo 8: leitor torcendo pela virada do Athletico; terminou 1x1 (empate decide o 13 de muitos).
- Contexto de tabela (fora do escopo da Loteca): Botafogo e Inter rebaixados, Grêmio se salva.

## 03/12 — bolão do Vovô e matriz (leitura das imagens `1286-VOVOTECA-CORRIGIDO.png` e `1286-SUGESTOES-D-T-Z.png`)
- **Bolão A oficial (7D+1T, 384 combinações, custo R$ 768, 12 cotas de R$ 86,40; Princesa da Sorte 007088):** 12 · 2 · 1X2 · 1X · 1X · 1 · 1X · 1 · 1 · 1 · 1X · 12 · 12 · 1. **13 acertos** (erro só no jogo 8, seco no Athletico, saiu X). P14 pelo consenso 0,843%, P(≥13) 6,05%. Gravado em `cartoes/1286-vovoteca-bolao` e `dados/cartoes.csv`.
- **Matriz (14 secos, só referência):** 1 · 2 · 2 · 1 · 1 · 1 · 1 · 1 · 1 · 1 · X · 2 · 1 · 1. 11 acertos (erros 3, 8 e 11). Sugestões de duplo: 4 (1X), 9 (1-2), 10 (1X), 11 (1X), 12 (X2); triplo no jogo 3 (que saiu X); "zebra destruidora": Botafogo (não saiu).
- **Disputa 1286:** João 13 (R$ 288), Claude 13 (R$ 162), Vovô 13 (R$ 768). Os três erraram o mesmo jogo.

## 03/12 — VovoPrevisão (Vovô, após os 14 jogos; "previsão matemática, pode não significar o rateio oficial")
- **14 acertos: entre 900 e 1.200 apostas ("prêmio diminuto"). 13 acertos: acima de 20 mil apostas ("meramente simbólico").**
- Cruzamento com o modelo (multidão independente, resultados reais): ~790 apostas com 14 e ~9.800 com 13. O Vovô fica acima nos dois. Nossa previsão gravada antes do corte (36 e 586) estava longe, porque era anterior aos resultados; o "palpite" de 50–400 para o 14 (03/12) estava baixo.
- Histórico do Vovô: 1284 previu 59–73 (14) e 2.500+ (13); oficial foi 111 e 5.810 (previsão baixa). 1285 previu 0 de 14 e 0–1 de 13; oficial foi 0 e 0 (acertou).
- Prêmio implícito: 14 ≈ R$ 2.100 a R$ 2.800 por aposta (pote R$ 2,5 mi); 13 ≈ R$ 6 a R$ 10 (5,5% da arrecadação / 20 mil+), bem abaixo do chute de R$ 15–60.
- Aguardando rateio oficial da Caixa (quinta 03/12).
