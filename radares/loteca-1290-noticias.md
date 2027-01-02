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

## Atualização (16/12 à noite): post do Vovoteca (47 comentários), imagens e jogos de meio de semana

### Fato confirmado (resultados de 16/12, ESPN, Sky Sport, ANSA, Lega Serie A)
- **Crystal Palace 1x0 Sunderland** (Carabao Cup, gol de Timber, 42'). Os dois voltam a se enfrentar no **jogo 7** em 20/12 (4 dias depois). Palace foi às semifinais.
- **Napoli 1x1 Fiorentina, Fiorentina vence nos pênaltis** (Coppa Italia, 16/12). Dois expulsos aos 90'+6: McTominay (Napoli) e Viery (Fiorentina). Fiorentina (**jogo 3**, em casa contra o Bologna) joga de novo em 20/12; Napoli (**jogo 12**) está fora da Copa.
- **Bologna 1x1 Palermo, Bologna avança nos pênaltis** (Coppa Italia, 15/12). Bologna é visitante no **jogo 3**.
- Placar de pênaltis divergente entre fontes (5-4 e 6-5): não afeta nada aqui.

### Dado do Vovoteca (opinião de analista; a Bolsa já está na média por decisão do João em 17/11)
- A Bolsa 1290 (14/12) da imagem **bate com o `BOLSA` do `loteca_1290.py` nos 14 jogos**. Odd total 5.408.
- "Analisando a bolsa": jogos "dignos de triplo" = **3 Fiorentina x Bologna, 7 Sunderland x Palace, 11 Genoa x Udinese**; maior tendência de empate = 8 Torino x Cagliari e 11 Genoa x Udinese; melhores favoritos = Barcelona, Arsenal, Brighton, Vallecano; "surpresas de respeito" = vitória da Juve e empate no jogo 14 (Bilbao x Betis).
- Prazo: o Vovô diz 15h45 de sábado; a **página oficial da Caixa diz 15h**. Vale 15h.
- Bolões do Vovô e de lotéricas parceiras: a partir de quarta 16/12; os do Matheus entram na quinta.
- Planilha de desempenho (lida da imagem; conferir antes de usar): aproveitamento em casa/fora do mandante/visitante. Barcelona 88% em casa, Sociedad 37% fora; Roma 90%, Juventus 38%; Fiorentina 29%, Bologna 54%; Vallecano 54%, Málaga 8%; Brighton 76%, Ipswich 17%; Arsenal 90%, Man United 12%; Genoa 46%, Udinese 24%; Atalanta 58%, Napoli 38%; Chelsea 67%, Aston Villa 57%; Athletic 50%, Betis 62%; Celta 37%, Atlético 78%.

### Comentários de leitores (relato, não confirmado)
- Barça jogou a Copa do Rei com reservas e venceu o Zaragoza por 3x0 (15/12). Leitor diz que "a Juventus perdeu hoje": o PSG 1x0 Juventus de 16/12 que aparece na ESPN é da Champions **feminina**, então não vale para o jogo 2.
- Pascoal (comentário 5): reclama que a Caixa reduziu o fundo de 13 para 10% e o acumulado final 0/5 para 10%. Bate com o regulamento atual e com o rateio do 1289 (13 apostas × R$ 9.377,62 = 3,85% da arrecadação).
- Sobre o acumulado de R$ 2.485.346,87: o Vovô diz "acúmulo natural final zero somado ao acúmulo do 1289"; minha conta bate o número com 1ª faixa acumulada + reserva do especial. **Não resolvido.** A estimativa da Caixa (R$ 3,5 mi) é compatível com a minha leitura, não com uma reserva separada de R$ 2,49 mi.

### Implicações para a decisão (sem ajuste de probabilidade; ajuste por notícia segue zero)
- Os jogos 3, 7 e 11 são os de três vias no nosso modelo (X e 2 a ≤ 3 p.p.); coincide com "digno de triplo" do Vovô. A fronteira por maximin já coloca triplos nos jogos 3 e 7.
- Fiorentina (jogo 3) e Palace/Sunderland (jogo 7) jogaram no meio da semana; tag `desgaste`, a medir depois (aprendizado 4 do 1280).
- **Nenhuma zebra com evidência** (exige 2 de 4 sinais): Barcelona tem desfalques, mas o mercado já os incorpora (86,7% no mandante); sem divergência vs mercado nem movimento de odds medido.

## Vídeo Vovoteca TV do 1290 (17/12, "Mega acumulado de 3,5 milhões", transcrição automática; opinião de analista)
Não é fonte independente do mercado: usa a Bolsa e a planilha de desempenho casa/fora. Registrado só para comparar com o nosso cartão.
- **Matriz do Vovô** (14 secos + 5 duplos + 1 triplo): jogo 1 Barcelona (1); 2 Roma, duplo **1X** (diz que a Juve é "boa surpresa"); 3 Fiorentina x Bologna, duplo **1 2**; 4 Vallecano (1); 5 Brighton (1); 6 Forest, duplo **1X**; 7 Sunderland x Palace, matriz X e **triplo** sugerido; 8 Torino (1), com **Cagliari como zebra da rodada**; 9 Atlético (2); 10 Arsenal (1); 11 Genoa, duplo **1 2**; 12 Atalanta (1); 13 Chelsea x Aston Villa, duplo **1X** ("duplo de valor"); 14 Athletic x Betis sem marca explícita, tende ao empate.
- **Nosso 4D+2T** (triplos 3 e 7; duplos 6 1X, 8 1X, 11 1X, 12 12). Coincidem: triplo no 7 e duplo 1X no 6. Diferem nos jogos **2 e 13** (ele cobre, nós ficamos secos no mandante): são justamente os secos mais frágeis do nosso cartão (Roma 50,2%, Chelsea 47,6%). Ele deixa seco o 8 e o 12, onde o modelo põe duplo.
- **Aviso de jogo:** o vídeo cita que Palace x Sunderland (16/12) foi "FA Cup"; foi a **Carabao Cup** (Palace 1x0). Diz que o Everton não perde em Forest desde 1996: **não verificado**.
- **Conflito de interesse a lembrar:** ele recomenda bolões de lotéricas "parceiras" que patrocinam o canal (Arena da Sorte, código 019265). A recomendação não é independente.
- **Bolões do Vovô no 1290:** "caçador moderado" (A) e "caçador total": 9 duplos, 14 cotas de R$ 98,74. Conta: 9D = 512 combinações = R$ 1.024; ÷ 14 × 1,35 = R$ 98,74, ou seja, o cartaz inclui tarifa de 35%.
- Prazo: ele repete 15h45 de sábado. A página oficial da Caixa diz 15h. Vale 15h.

## Segunda opinião do vídeo Vovoteca TV (17/12/2026) — análise

**Fato × opinião.** O vídeo usa a mesma Bolsa e a mesma planilha casa/fora que já líamos, então **não é fonte independente do mercado**. O que ele traz de novo é contexto (sequências recentes, escalação de calendário). É **opinião de analista**; ajuste por notícia no cartão segue **zero**.

**Onde o vídeo apoia o nosso 4D+2T:** triplo no 7 (Sunderland x Palace) e duplo 1X no 6 coincidem; duplos 1X no 8 e 11 e 12 no 12 combinam com Cagliari fraco fora, Udinese lanterna e Napoli em má fase.

**Onde diverge:** jogos **2 (Roma)** e **13 (Chelsea x Villa)**, que ele cobre e nós deixamos secos (nossos secos mais frágeis, 50,2% e 47,6%), e o **Cagliari como zebra** no 8 (nosso 1X deixa o 2 de fora).

**Custo de cada troca (cenário base e pior caso/maximin, jogos independentes):**

| Cartão | Custo | P(14) base | P(14) pior |
|---|---|---|---|
| Nosso 4D+2T (padrão) | R$ 288 | 0,506% | 0,313% |
| Matriz do Vovô (5D+1T) | R$ 192 | 0,233% | 0,159% |
| Nosso, duplo do 12 trocado pelo 13 (1X) | R$ 288 | 0,359% | 0,237% |
| Nosso, duplo do 8 trocado pelo 13 (1X) | R$ 288 | 0,480% | 0,300% |
| Nosso, duplo do 8 trocado pelo 13 (2X) | R$ 288 | 0,479% | 0,300% |
| Nosso, duplo do 11 trocado por 12 | R$ 288 | 0,487% | 0,306% |
| Nosso, duplo do 8 trocado por 12 (cobre Cagliari) | R$ 288 | 0,461% | 0,293% |

Nenhuma troca bate o padrão no modelo; as alternativas custam de 2% a 30% de P(14). **Conclusão: nenhuma marca muda agora.** Decidir de novo no refresh de sexta.

**Calendário de copas que o vídeo não citou (fato, fontes: Twenty Clubs, Xinhua, Marca, 17/12):** Carabao: Palace 1x0 Sunderland, Liverpool 4x2 Bournemouth, City 5x0 Bradford. Copa del Rey: Barcelona 3x0 Zaragoza (15/12), Atlético 5x0 Arosa, Betis 3x0 Zamora, Real Sociedad 2x1 Reus, Osasuna 1x2 Rayo Majadahonda (eliminado pelo time da 3ª divisão); **Athletic joga em Granada em 17/12 à noite** (jogo 14 do cartão: Athletic seco, 48,4%), Real Madrid em Ávila. Rotação/desgaste só se confirma nas escalações de sábado; não vira ajuste.

## Bancada da Loteca #28 (YouTube, 17/12/2026, 29 min) — leitura integral

**Natureza:** opinião de analista de um canal que vende bolões (Arena da Sorte, lotérica 019265). Não é fonte independente do mercado. Transcrição veio traduzida para o inglês; o original é em português. Ajuste por notícia no cartão: zero.

**Bolões deles:** dois, cada um com 6 duplos e 2 triplos (aprox. R$ 1.152 por cartão). O bolão A põe triplo nos jogos 13 e 14 (segunda-feira) para "decidir no sábado e domingo". Isso é conforto de calendário, não probabilidade. O bolão B caça zebras (pagar mais, regra que o projeto proíbe como critério).

**Marcas citadas (opinião):** travas no 1 (Barcelona), 4 (Rayo), 5 (Brighton), 10 (Arsenal); jogo 3 e 7 duplo/triplo; jogo 6 "coluna do empate pode ser interessante" (Forest 3 empates seguidos); jogo 8 "parece empate"; jogo 9 **duplo no Atlético** (Celta com 8 empates em 16 jogos, o maior número da liga, 5+ jogos sem vencer; Atlético 3 jogos sem vencer); jogo 11 Genoa trava, empate possível; jogo 12 sem marca; jogos 13 e 14 triplo.

**Contra o nosso 4D+2T:** só o jogo 9 (eles cobrem X2, nós seco 2 a 50,8%). Custo no modelo de cobrir o 9 mantendo R$ 288: tirar o duplo do 8 = −5,7% de P(14); do 6 = −6,5%; do 11 = −10,8%; do 12 = −18,1%. Passar para 5D+2T (R$ 576, teto de R$ 600) = +52,4% (0,770%), mas fora da estrutura padrão e com retorno por real menor.

**Inconsistências no texto:** Cagliari aparece como 12º, 13º e 14º; "super favorito traz zebra" é narrativa (favoritos fortes são bem calibrados no histórico do projeto); o jogo Napoli x Fiorentina da Copa da Itália (16/12, 1x1, Napoli eliminado nos pênaltis) é posterior à gravação. Taxas de empate por time (Celta 8 em 16) **não verificadas** por nós; o teste de "tendência de empate" fica para a avaliação dos 30 concursos.

## Refresh de sexta 18/12/2026, 16h BRT (Kalshi 19/20/21, desfalques)

**Kalshi** (CSVs `dados/odds/kalshi_1290_{sab19,dom20,seg21}_2026-12-18_16xx_BRT.csv`) contra a coleta de 16/12: sem mudança em 11 dos 14 jogos. Mudanças ≥ 1,5 p.p.: jogo 9 Celta +1,9 / Atlético −2,2; jogo 12 Atalanta +3,0 / Napoli −3,0 (dispersão entre fontes foi a 4,8 p.p.: sinal de notícia); jogo 14 Athletic +2,0. Polymarket **não** refrescado (o `polymarket.py` está fixo nas consultas do 1281 e quase todos os mercados têm volume baixo).

**Consenso novo (Shin, 4 fontes):** P(14) do cartão atual 0,501% (era 0,506%). A melhor 4D+2T continua sendo a nossa: triplos 3 e 7, duplos 6, 8, 11, 12. Nenhuma marca muda.

**Notícias confirmadas (fato):** Barcelona: Pedri e Espart disponíveis para poucos minutos; Lamine Yamal, De Jong e Christensen fora (Flick, 18/12). Napoli: Giovane com lesão de alto grau (fora até fev/2027), Beukema, Buongiorno, Meret, Vergara e Neres fora; De Bruyne improvável, Anguissa em dúvida/disponível conforme a fonte (Goal.com, Sky Sport, Sports Mole). Atlético: sem Julián Álvarez (provável), Sørloth, Baena, Lookman e Hjulmand (lesão no jogo da Copa); Grimaldo e Romero voltam (AS, Mundo Deportivo, 18/12). Atlético tem 3 jogos de liga sem vencer e 8 dos últimos 9 pontos perdidos.

**Jogo 9 (Celta x Atlético):** continua seco no 2 (50,3%, gap 2º–3º = 3,6 p.p.). Dois sinais fracos a favor do X/1 (desfalques já precificados desde 13/12, movimento de 2 p.p.), nenhum com divergência ≥ 3 p.p. Não entra como zebra com evidência. **Prazo:** conferir no app (Caixa diz sábado 19/12 às 15h).

## VovoEnquete 1290 "FS" (print postado pelo Vovoteca, 18/12, 2.724 votos) — leitura

**Fato:** parcial de sexta, divulgada pelo Vovoteca (não votamos). Parcial costuma inflar favoritos e, aqui, também o X (linhas somam 100%). Não é o fechamento (só sai na imagem `PLACAR-14` depois dos jogos).

**Multidão × mercado (consenso 18/12), resultados com sinal:**
- Público inflado (multidão > mercado + 10 p.p.): jogo 6 X (50,1 × 28,4), 9 Atlético (66,7 × 50,3), 10 Arsenal (81,1 × 71,0), 11 Genoa (67,0 × 42,4), 12 X (43,5 × 24,5), 13 Chelsea (61,5 × 47,5), 14 X (36,6 × 24,9).
- Valor escondido (mercado ≥ 15% e Lev ≥ 1,25 ou Δ ≥ 8 p.p.): jogo 3 Fiorentina, 6 Forest e Everton, 7 Palace, 8 Cagliari, 9 Celta e X, 11 Udinese, 12 Napoli (39,9 × 14,1), 13 Aston Villa, 14 Athletic (48,9 × 29,0), 2 Juventus, 4 Málaga. **Não são zebra**; contam como um sinal só.

**Par do duplo (regra do passo 5/6):** jogo 6 tem 2º e 3º a 1,9 p.p. (X 28,4 × 2 26,5), logo decide-se por evidência ou pela menor concentração com a multidão. A multidão tem 50,1% no X e 15,8% no 2. Pela concentração o duplo seria **12**, não 1X. Evidência de jogo é mista (Forest com 3 empates seguidos; Everton 5 jogos sem vencer, 3 derrotas seguidas fora).

**Estimativa de E[prêmio]** (`premio_esperado`, multidão independente, arrecadação R$ 3 mi, acumulado R$ 2,05 mi, 200 mil simulações; só ranking, o nível absoluto não é confiável):

| Multidão usada | Atual (6=1X) | 6=12 | 6=12 + 9=X2 + 8 seco |
|---|---|---|---|
| 100% enquete | R$ 312 | R$ 459 | R$ 711 |
| 50% enquete + 50% mercado | R$ 229 | R$ 271 | R$ 332 |
| 0% enquete (multidão = mercado) | R$ 316 | R$ 293 | R$ 284 |

P(14): atual 0,501% · 6=12 0,488% (−2,6%) · terceira opção 0,463% (−7,6%). Pior cenário (maximin): 0,310% · 0,306% · 0,301%.

**Limites:** o modelo trata a multidão como independente (no 1280 saíram ~6× mais ganhadores que a conta simples; no 1286 a cauda foi subestimada), então retornos acima de 100% são otimismo do modelo, não vantagem. A parcial muda até o fechamento. Mudar a escolha de **quais jogos levam duplo** com base em E[prêmio] é troca de objetivo do otimizador (item 3 da auditoria, ainda pendente); só o par do jogo 6 cabe na regra atual.

## Comentários do Vovoteca (18/12, parciais da enquete) — leitura

Opinião de leitores e do Vovô, não verificada, nenhuma como fonte independente. **Vovô (11h47):** bolões esgotando, prêmio deve passar de R$ 3,5 mi; concurso "atípico" e provavelmente o último de 2026, com pausa de uma semana. **Leitor (13h10):** 90% dos bolões vão secos no Brighton, muitos secos no Torino e 1X no Nottingham; empate do Brighton + vitória do Everton + empate do Torino derrubaria ~80% (número do leitor, sem fonte). **Confere com nossos dados:** os jogos 5, 6, 7 e 8 começam juntos às 11h de domingo (Kalshi); no 1289 os empates de Atlético (2x2 Valencia) e Inter (3x3 Torino) pesaram nos erros. Qualitativamente reforça a concentração da multidão no 1X do jogo 6 vista na enquete, sem mudar nenhum número. A decisão sobre o par do jogo 6 segue com o João.
