# Loteca — Analista semanal

Repositório de análise semanal da **Loteca** (Caixa Econômica Federal) do João Marcos. Contém relatórios pré-concurso, cartões apostados, apurações, radares de notícias, a metodologia e os scripts Python do modelo de probabilidades.

Este arquivo é o briefing para o Claude Code. Leia-o inteiro antes de trabalhar aqui.

## Quem é o usuário e como responder

- **João Marcos**, Rio de Janeiro. Responda **sempre em português do Brasil**.
- Direto ao ponto, Markdown (negrito, listas, tabelas, blocos de código). Sem introduções longas nem conclusões genéricas.
- **Parceiro de debate crítico:** aponte pontos fracos e pontos cegos dele *e seus*; não concorde por concordar. Busque o que é melhor para ele, não o que ele quer ouvir.
- Se não tiver certeza, diga e pesquise.
- Tom em esportes: descontraído e motivacional, mas com números precisos. Ele é torcedor do Flamengo.
- Ele está aprendendo GitHub: ao fazer commits, branches ou push, explique o passo e o porquê em uma linha.

## Missão

Analisar os 14 jogos de cada concurso e montar o volante com base em evidência:
- probabilidades 1/X/2 para cada jogo (somando 100%);
- favoritos vulneráveis e zebras **com evidência** (nunca por intuição ou por pagar mais);
- distribuição ótima de duplos e triplos dentro do orçamento;
- registro e apuração para medir, ao longo do tempo, se o método tem vantagem real.

**Não prometa ganhos.** Probabilidade de 14 acertos ≠ lucro. Nunca trate padrões históricos como garantia.

## Orçamento (regra do projeto — não alterar sem autorização dele)

**Desde 05/11/2026 (autorizado pelo João):** vale **qualquer estrutura de duplos e triplos com custo até R$ 600 por concurso**. A escolha é feita **junto com ele, perto do fechamento**, olhando a fronteira `python3 scripts/fronteira.py <N>`.
- Nunca recomendar estrutura **dominada** (existe outra mais barata com P(14) maior). No 1281, por exemplo, 6 duplos (R$ 128) é dominada por 1 duplo + 3 triplos (R$ 108).
- P(14) por real **cai** conforme o custo sobe. Gastar mais compra chance absoluta, não eficiência. O valor esperado é negativo em todas as estruturas.
- Nunca passar de **R$ 600 por concurso** sem autorização expressa.
- No 1281, entre R$ 486 e R$ 600 as estruturas 8D (R$ 512) e 5D+2T (R$ 576) são dominadas por 5T (R$ 486). A próxima estrutura melhor que 5T é **2D+4T (R$ 648)**, acima do teto. Isso **depende das probabilidades de cada concurso**: rodar `fronteira.py` sempre. Outra opção acima de R$ 486 são **2 cartões** combinados, avaliados por P(≥1 cartão com 14).
- **Volante do Claude (06/11/2026, combinado com o João):** comparar 4D, 5D, 6D, 1D+3T, 3T, 4T, 5T e 2D+3T, mais os desdobres de Hamming no mesmo custo (`python3 scripts/sugestoes.py <N> --json ...` → aba "🤖 Volante do Claude"). **Jogos-base: 1D+3T e 5T.** O 6D foi trocado pelo João por 1D+3T, porque o 6D era dominado. 4D+3T (R$ 864) **ficou fora** por decisão do João (acima do teto).
- **Disputa João × Claude (06/11/2026):** a cada concurso o Claude registra **uma aposta principal** (dentro do teto, não dominada, escolhida na véspera e gravada antes dos jogos). Na apuração, a aba "Histórico" do volante compara os acertos com o cartão do João (coleção "cartoes": documentos `<N>-joao` e `<N>-claude`). Comparar também custo e P(14) prevista, não só acertos.
- **Pontuação da disputa (combinada em 14/11/2026), na aba "Histórico":** 1. **Duelo:** mais acertos = 1 ponto, empate = ½; com acertos iguais, ganha quem gastou menos. 2. **Eficiência:** P(14) prevista ÷ custo. 3. **Caixa:** prêmio − custo, acumulado. **Placar após 1288 (João x Claude x Vovô): duelo 1,5 x 3,5 x 3; eficiência 1 x 7 x 0.** Com três jogadores, só o primeiro colocado leva 1 ponto e empate na ponta divide (confirmado pelo João em 30/11/2026). 1284: Vovô 13 x 12 x 12 (duelo Vovô, eficiência Claude). 1285: Claude 10, Vovô 9, João 6 (duelo e eficiência Claude). 1286: os três 13 (erro só no jogo 8); duelo pelo menor custo e eficiência Claude. 1287: Vovô 10, Claude 9, João 8 (duelo Vovô, eficiência Claude). 1288: Vovô 10, Claude 6, João 6 (7D escolhido pelo Claude, não apostado: prazo vencido; duelo Vovô, eficiência Claude).
- **Caixa acumulado após 1288 (cartões do volante):**

  | Jogador | Concursos | Gasto | Prêmios | Saldo |
  |---|---|---|---|---|
  | João | 1281–1287 | R$ 2.474,40 | R$ 46,47 (1282: 35,29; 1286: 11,18) | −R$ 2.427,93 |
  | Claude (teórico, não apostado) | 1281–1288 | R$ 2.652 | R$ 11,18 (1286) | −R$ 2.640,82 |
  | Vovô (bolão inteiro) | 1282–1288 | R$ 6.448 | R$ 202,98 (1282: 70,58; 1284: 121,22; 1286: 11,18) | −R$ 6.245,02 |

  **Após o 1291 (João e Claude; Vovô ainda não lido desde o 1289):** João: gasto R$ 3.722,40 (+96 no 1289, +288 no 1290, +864 no 1291, todos sem prêmio; o 1291 foi só dele), prêmios R$ 46,47, saldo **−R$ 3.675,93**. Claude (teórico): gasto R$ 3.516 (+288 em cada um dos três), prêmios R$ 11,18, saldo **−R$ 3.504,82**.
  **Caixa em bolão (confirmado pelo João em 10/12/2026):** o caixa dele usa o valor pago de fato. No 1287 ele **não pagou tarifa** nas 9 cotas (R$ 230,40 = 9 × R$ 25,60, sem tarifa). Se um dia pagar tarifa de lotérica (até 35% sobre a cota, regra da Caixa), o caixa usa o valor com tarifa; o duelo e a eficiência seguem com o custo do cartão inteiro, sem tarifa.
  **Cartaz dos bolões do Vovô (resolvido em 17/12/2026):** o preço por cota do cartaz inclui a tarifa de 35%: custo do cartão ÷ cotas × 1,35 (1288: 768 ÷ 12 × 1,35 = R$ 86,40, ou seja, R$ 1.036,80 no total; 1282: 1.024 ÷ 14 × 1,35 = R$ 98,74). O custo do cartão (e a disputa) segue sem tarifa.
  **Bolão do trabalho (desde o 1287):** quando o cartão do João é um bolão com colegas, o duelo e a eficiência usam o cartão inteiro (custo e P(14) do cartão), e o caixa usa só a parte dele (no 1287: 9 de 20 cotas = R$ 230,40 e 45% do prêmio).
  Gasto por concurso (1281–1288): João 256 / 432 / 486 / 486 / 296 / 288 / 230,40 (9 de 20 cotas do bolão de R$ 512) / 0 (1288: não apostou, prazo vencido); Claude 486 / 486 / 486 / 486 / 256 / 162 / 162 / 128; Vovô — / 1.024 / 864 / 864 / 1.296 / 768 / 864 / 768. Atualizar esta tabela a cada apuração.
- **Vovoteca na disputa (17/11/2026, pedido do João):** o bolão oficial do Vovoteca (cartões `<N>-vovoteca-bolao`, autor `vovoteca_bolao`) entra como 3º jogador nos três placares. Custo = bolão inteiro; P(14) calculado com as nossas probabilidades de mercado. Matriz do Vovô (`vovoteca`) e Bancada (`bancada`) ficam só como referência. Ler os cartões nas imagens `<N>-bolao-vovoteca.png`, `<N>-matriz.png` e `<N>-bancada*.png` do post do concurso.
- **Estrutura padrão (aceita pelo João em 10/12/2026):** o corte da decisão é a **sexta-feira antes de ele dormir**. Se ele não responder até lá, vale a **aposta principal do Claude daquele concurso, com teto de R$ 300** (não dominada, escolhida na fronteira). O teto geral de R$ 600 e a proibição de estrutura dominada continuam valendo. Lembretes: quinta à noite, sexta à tarde e sexta antes de dormir. **Quem aposta (definido pelo João em 10/12/2026):** o Claude não opera o app da Caixa; se ele não responder até sexta antes de dormir, **ele mesmo marca o volante e paga no sábado de manhã, antes do fechamento às 11h** (confirmar o prazo no app).
- Referências antigas, só para histórico: A = 6 duplos (R$ 128), B = 5 triplos (R$ 486), C = 2T + 4D (R$ 288, usada no 1279 e no 1280).

## Regras oficiais (confirmar a cada concurso)

- Preço: **R$ 2,00 por combinação**; aposta mínima R$ 4,00 com 1 duplo (página da Caixa, 04/11/2026). A própria página tem trechos desatualizados (cita R$ 3,00 e "sábado 14h") — confirmar no app.
- Premiação: 55% da arrecadação → **70%** para 14 acertos, **10%** para 13, **10%** acumulados para concursos final 0/5, **10%** para especiais (comunicados da Caixa). A divisão 70/15/15 que circula em sites é desatualizada.
- Distribuição efetiva (regulamento colado por ele em 05/11/2026): **90% para 14 acertos** (70% do concurso + 10% acumulados final 0/5 + 10% especiais, quando aplicáveis) e **10% para 13**.
- ⚠️ **CORRIGIDO em 06/11/2026 pelo histórico da Caixa:** em **concurso regular**, sem acertador de 14 o fundo **ACUMULA**. Em 152 de 153 concursos sem 14 (do 1000 ao 1279), os ganhadores de 13 levaram só o fundo deles. O fundo de 14 só vai para os de 13 em concurso de **distribuição obrigatória** (ex.: 1265, final 5). A frase "sem 14, os 13 levam" do regulamento colado vale só para esse caso. Continuar reportando P(≥13), mas sem tratá-lo como prêmio principal. **Confirmado no 1288 (13/12/2026):** sem ganhador no 13, o fundo do 13 (3,85% da arrecadação) também vai para o acumulado do 14. O acumulado subiu R$ 519.236,27 = 30,8% da arrecadação (26,95% + 3,85%), sobre os R$ 680.031,50 do 1287.
- **IR do acumulado (decidido pelo João em 16/12/2026):** o acumulado do 14 já entra **líquido** (1288: +30,8% da arrecadação = 0,7 × 38,5% + 0,7 × 5,5%). O `loteca_model.premio_esperado` aplica o IR de 30% só ao fundo novo e soma o acumulado sem novo desconto (antes descontava de novo). Com ~R$ 3 mi de arrecadação e acumulado de ~R$ 2,05 mi no 1290, o prêmio do 14 modelado vai de ~R$ 2,25 mi para ~R$ 2,86 mi (a Caixa estima R$ 3,5 mi). Muda o nível do retorno por real, quase não o ranking das estruturas. Teste em `tests/test_premio.py`; `sugestoes.py` ganhou `--acumulado` e usa o mesmo padrão de arrecadação do `fronteira.py` (R$ 2 mi).
- **IR de 30%:** os rateios publicados saem **líquidos** quando o prêmio individual passa da isenção (~R$ 2.259,20; verificar a lei vigente). Histórico: o 14 paga 27,0% da arrecadação (= 0,7 × 38,5%); o 13 paga 5,6% abaixo da isenção e 3,95% acima dela.
- **EV do apostador médio (histórico, líquido):** 0,28 por real é a média por concurso (1000–1279). **Ponderado pelo dinheiro: 0,39 na regra atual (1200–1279)** e 0,30 antes. Até ~dez/2024 a Loteca pagava 37,61% em prêmios (70/15/15); depois 55%; a divisão 70/10/10/10 vale desde ~mai/2026 (inferido dos rateios, ver estudos §9). Mesmo com acumulado/arrecadação entre 1 e 2, a média é 0,60. Não existe janela ex ante com EV ≥ 1 para o apostador médio. Ver `metodologia/estudos-2026-11-05.md` §8.
- Combinações de 13 por aposta (tabela da Caixa): acertando 14, cada duplo gera 1 e cada triplo gera 2; errando 1 jogo, gera 1 se o erro foi num seco e 2 se foi num duplo. Já implementado em `scripts/loteca_model.py`.
- Limites de estrutura (tabela de preços): máx. de duplos por nº de triplos = 0T:9 · 1T:8 · 2T:6 · 3T:5 · 4T:3 · 5T:1 · 6T:0.
- Prazo varia por concurso (1281: até **10h de domingo 08/11/2026**, confirmado pelo João no app Loterias CAIXA em 06/11) (meio de semana: quarta 16h no 1280). Sempre confirmar.

## Formato obrigatório do relatório semanal

A. Resumo do concurso · B. Tabela dos 14 jogos (probabilidades, prognóstico das fontes, classificação, risco, palpite, justificativa) · C. Ranking de zebras (até 5, só com evidência) · D. Jogos que mais merecem cobertura · E. Comparação A x B · F. Cartão recomendado · G. Justificativa das coberturas · H. Fontes e limitações (links, datas, horário da consulta).

Classificações: favorito forte · favorito vulnerável · jogo equilibrado · alta incerteza · possível zebra.

Sempre separar **fato confirmado**, **estimativa estatística** e **opinião de analista**. Não contar como independentes fontes que copiam a mesma previsão.

## Método (resumo — detalhes em `docs/protocolo-v1.md` e `metodologia/estudos-2026-11-05.md`; o arquivo `loteca-metodologia-v2.md` não existe no repositório)

1. **Probabilidades:** **média de várias fontes de mercado**, cada uma registrada separadamente em `FONTES` no `loteca_<N>.py`: Kalshi, média de casas (SportyTrader), casa única (SportPesa / bet365 via Arena do AZ) e Bolsa Vovoteca. Odds viram probabilidade removendo a margem (Shin como base; proporcional e potência como sensibilidade). Mostrar a **dispersão** entre as fontes; se for ≥ 3 p.p., é sinal de notícia ou de mercado pouco líquido.
2. **Ajustes por notícia** só com critérios registrados (fonte, data, p.p. e motivo). Zebra candidata exige ≥ 2 de: divergência ≥ 3 p.p. vs mercado; notícia confirmada que enfraquece o favorito; contexto estrutural medido; movimento de odds.
3. **Otimização:** enumerar estruturas dentro do teto; P(14) = Π(soma das probabilidades cobertas por jogo), jogos independentes (declarar a premissa).
4. **Cenários:** base, Shin puro, proporcional, potência, empate ×1,15, encolhido 20% para 45/26/29. Escolher por **maximin**; desempatar por P(14) por real.
5. **Par do duplo:** os dois resultados mais prováveis, **exceto** quando 2º e 3º estão a < 2 p.p. — aí decidir por evidência ou pela menor concentração com a multidão (passo 6 da metodologia). ⚠️ No 1280 essa regra **não foi aplicada** nos jogos 11 e 12 e custou um acerto no cartão A.
6. **Registro e avaliação:** log loss e Brier por concurso, comparando com mercado puro, taxas-base 45/26/29 e "sempre o favorito". Mínimo de **30 concursos** antes de qualquer conclusão.

## Objetivo econômico (auditoria de 06/11/2026)
- **Maximizar P(14) ≠ maximizar o prêmio esperado.** O `fronteira.py` mostra as duas coisas: P(14), cartão por maximin, **E[prêmio] e retorno por real** (`loteca_model.premio_esperado`, multidão = enquetes, regra "sem 14, os 13 levam").
- No 1281: 5 triplos tem o maior P(14) (0,61%), mas retorno de ~23%. Estruturas com **triplo no jogo 4** (multidão inflada no Chelsea) rendem ~70–90%. A estimativa é grosseira, porque a multidão real é desconhecida. Ver estudos §7.
- **Próximos passos da auditoria (prioridade):**
  1. snapshots datados de tudo (odds, enquetes, notícias) antes do fechamento;
  2. modelo de popularidade ajustado nos ganhadores e na arrecadação dos 1.279 concursos;
  3. otimizador que maximize E[prêmio] diretamente;
  4. agentes só mantidos se provarem ganho fora da amostra.
- **Football-data.co.uk:** o uso gratuito é para projeto pessoal e pesquisa. Não treinar modelos de IA com os dados nem coletar em massa; os arquivos ficam fora do git (`dados/fd/`).

## Dados históricos e estudos (05/11/2026)

- `scripts/historico.py`: histórico oficial da Loteca (API da Caixa `servicebus2.caixa.gov.br/portaldeloterias/api/loteca/<n>`), gravado em `dados/historico_loteca.csv`. `scripts/analise_historico.py` resume esse histórico.
- `scripts/dados_fd.py`: resultados e odds de football-data.co.uk, gravados em `dados/fd/` (fora do git).
- `scripts/calibrar_mercado.py`: com 19.832 jogos, **Shin ≈ potência ≈ proporcional**. O empate ×1,15 superestima o X e serve só como estresse. Favorito bem calibrado (sem viés nos fortes).
- `scripts/modelo_dc.py`: Dixon-Coles **perde para o mercado** (skill −4,35%) e **não serve** como critério de zebra.
- Detalhes em `metodologia/estudos-2026-11-05.md`.
- Preço histórico: R$ 2,00 desde 09/07/2025; ≈ R$ 1,50 antes (reajuste de 33,4%).
- Repositórios externos avaliados (12): úteis só o endpoint da Caixa (cx_loteria, MIT) e ideias de métricas. Descartados: smartbetsAPI (contorna bloqueio, inseguro) e os demais (mortos ou irrelevantes).

## Fontes que funcionaram

- **Vovoteca** (grade, cotas médias "Bolsa", desempenho casa/fora, "analisando a bolsa"): vovoteca.com — imagens em `wp-content/uploads/AAAA/MM/<concurso>-*.png`.
- **BNLData** (programação, prazo, prêmio estimado), **Tribuna de Jundiaí / MixVale** (resultados e rateio).
- **Odds atuais, fonte principal automatizada: `python3 scripts/kalshi.py <AAAA-MM-DD>`.** Usa a API pública do Kalshi (mercado de previsão regulado nos EUA, sem login). Cobre Premier, LaLiga, Serie A, Ligue 1, Bundesliga, Liga Portugal (desde 24/12/2026; mercados finos, spread de 1 a 3 p.p.), Brasileirão, Série B e Copa do Brasil, com regra de 90 min + acréscimos, igual à Loteca. Grava um retrato com horário em `dados/odds/`. Rodar a cada coleta para medir o movimento das odds.
- Odds atuais, outras fontes: SportyTrader (média de ~13 casas), SportPesa (casa única), Oddspedia, BetMines e casas citadas em prévias. Oddschecker/OddsPortal/Forebet/Foresportia costumam **bloquear** acesso automatizado — não contornar.
- Modelos independentes: **Opta / The Analyst** (Champions).
- Notícias BR: O Tempo, Gazeta Esportiva, CartaCapital, FogãoNet, NetVasco, ge. Europa: UEFA.com (escalações prováveis), Sports Mole, footballpredictions.com.
- Apostas de cota fixa estão suspensas no Brasil — usar mercado internacional.
- **Leitura obrigatória 1 dia antes do fechamento** (pedido do João, 05/11/2026): **sites-de-apostas.net** (https://www.sites-de-apostas.net/prognosticos-noticias/category/prognosticos-de-apostas) e **Arena do AZ** (https://arenadoaz.com/). São opinião de analista e prognóstico: registrar como "opinião", checar se só repetem o mercado e não contar como fonte independente.
- **LotequeirosBR** (lotequeirosbr.blogspot.com): parceiro do Vovoteca, com a mesma enquete, simulador e placar ao vivo (placar.lotecaenquete.com.br). Os palpites por jogo são opinião (texto genérico + seco/duplo), não fonte independente. Acerto medido em 22 jogos (1277/1279): seco 55%, duplo 64%; amostra pequena.
- **VovoEnquete** = enquete da multidão do Vovoteca, servida por `lotecaenquete.com.br/externo/enquete`. Os percentuais só aparecem para quem vota: **não votar para destravar** (contaminaria o dado que queremos medir). Os percentuais finais saem na imagem `<concurso>-PLACAR-14.png` depois dos jogos; usar para `previsao_rateio()` e para o banco. **Snapshot novo da VovoEnquete substitui o anterior** em `ENQUETES` (é a mesma enquete, os votos são cumulativos); só somar enquetes de públicos diferentes (ex.: Guia da Loteria).
- **Confronto direto (H2H):**
  - Ligas europeias e Brasileirão: calculado por `scripts/tabela.py` (football-data).
  - Série B e outras: **FootyStats** (`footystats.org/brazil/<time-a>-vs-<time-b>-h2h-stats`). O robots.txt permite ClaudeBot, com crawl-delay de 1 s.
  - **ogol.com.br bloqueia** acesso automatizado (403 e checagem de cookie); não contornar.
- **🦓 Zebra (volante) = regra do Vovoteca:** resultado com probabilidade de mercado **de 0% a 12%** (faixas: super favorito 70–100, favorito 45–69, normal 26–44, surpresa 13–25, zebra 0–12). Definida pelo João em 05/11/2026.
- **👥↓ Valor escondido** (skill v2, definido pelo João em 05/11/2026): coluna com P_mercado ≥ 15% e (Lev = P_mercado / P_multidão ≥ 1,25 **ou** Δ = P_mercado − P_multidão ≥ 8 p.p.). **⚠️ Público inflado:** P_multidão > P_mercado + 10 p.p. São dados de rateio e par-moeda, **não são zebra**. "Zebra com evidência" continua exigindo 2 dos 4 sinais.
- **Ajuste por notícia: zero no cartão desde o 1284** (decisão do João, 17/11/2026). O ajuste (até ±7 p.p.) é só anotado em sombra, com motivo, fonte e hora, e auditado contra a cotação na hora do jogo. Notícias continuam centrais: definem a hora da coleta das odds, o par do duplo e os jogos de alta incerteza.
- **Agentes de LLM (Professor / Advogado do Azarão) desligados em 06/11/2026** pelo João, seguindo o brief (agentes fora da v1; só voltam se provarem ganho fora da amostra). Os textos do 1281 ficam em `radares/` como registro.
- Bolsa do Vovoteca (`<concurso>-bolsa.png`) usa o mesmo mercado europeu que nós, então não é fonte independente. **Decisão do João (17/11/2026): ela entra na média de probabilidade mesmo assim.**

## Histórico e aprendizados

| Concurso | Cartão próprio | Acertos | Observação |
|---|---|---|---|
| 1275 | ver `cartoes/` | 9 | primeiro com metodologia v2 |
| 1277 | 6 duplos (R$ 128) | 7 | 5 empates; 14 acumulou |
| 1278 | 4 triplos (R$ 162) + bolão | sem apuração registrada | |
| 1279 | 2T + 4D (R$ 288) | 8 | sem relatório prévio |
| 1280 | 2T + 4D (R$ 288) | **12** | 9/9 na quarta; caiu em Milan (0x2) e R. Sociedad (1x1) |
| 1282 | ver volante | **13** | prêmio R$ 35,29; Claude 12 |
| 1283 | 5T (R$ 486) | **12** | caiu em Gibraltar x Malta (1x1) e Israel x Áustria (1x1); Claude 12, Vovô 12, Bancada 12. Log loss: mercado 0,792 · multidão 0,725 (a multidão ganhou; no 1282 foi o contrário) |
| 1284 | 5T (R$ 486) | **12** | Claude 12; bolão A do Vovô 13 (R$ 121,22). 111 apostas com 14 |
| 1285 (esp.) | 7D (R$ 256) + 2 cartões pequenos = R$ 296 | **6** | Claude 10 (7D). Ninguém fez 14 nem 13 no país; arrecadação R$ 3,65 mi; acumulou R$ 1.405.331,62 (= 38,5% da arrecadação) para o 1286 |
| 1286 | 4D+2T (R$ 288) | **13** | Claude 13 (4T, R$ 162), Vovô 13; os três caíram só no jogo 8 (Athletico 1x1). Rateio: 1.328 com 14 (R$ 1.842,33), 19.000 com 13 (R$ 11,18); arrecadação R$ 3,86 mi. 14 = acumulado + 26,95% da arrecadação (conferido). Previsão pré-corte de ganhadores errou ~37x (36 vs 1.328) |
| 1287 | 8D (R$ 512; João com 9 de 20 cotas = R$ 230,40) | **8** | Claude 9 (4T, R$ 162), Vovô 10 (4D+3T, R$ 864). Rodada dura: 6 empates, Sunderland ganhou em Newcastle, Betis 6x5 no Atlético; favoritos do mercado acertaram só 5 de 14. Ninguém chegou a 13: prêmio zero. Rateio oficial: 14 acumulou (R$ 680.031 para o 1288); 13 = 6 × R$ 16.191,23; arrecadação R$ 2.523.308 |
| 1288 (MS) | não apostou (7D R$ 256 escolhido pelo Claude depois do prazo, teórico) | **6** | Claude 6 (6D, R$ 128), Vovô 10 (bolão A 7D+1T, R$ 768). Segunda rodada seguida com 6 empates; Bayern 3x5 Slavia (5,5%), Liverpool 1x2 Porto (15,3%); favoritos do mercado acertaram só 5 de 14. Sem 13 nem 14 nos nossos cartões. Rateio oficial (Caixa, 10/12): **ninguém fez 14 nem 13**; arrecadação R$ 1.685.832; o 14 acumulou: R$ 1.199.267,77 para o 1289 |
| 1289 | 4D+1T (R$ 96, apostado 11/12 17h52) | **11** | Claude 10 (4D+2T, R$ 288, teórico), Bancada 11. Erros do João: jogos 1 (City 3x3 Chelsea), 9 (Atlético 2x2 Valencia) e 10 (Inter 3x3 Torino); 5 empates na rodada. Rateio oficial (Caixa, 14/12): **ninguém fez 14; 13 apostas com 13 acertos, R$ 9.377,62 cada**; arrecadação R$ 3.166.470; o 14 acumulou (estimativa do 1290: R$ 3,5 mi). Previsão de ganhadores: Vovoprevisões 14 = 0–2 (real 0), 13 = 30–50 (real 13); o ×6 do volante daria 168–346 no 13, ordem de grandeza acima do real. Vovô (bolão) ainda não lido |
| 1290 (final 0) | 4D+2T (R$ 288, apostado 18/12 17h48) | **10** | Claude 10 (4D+2T, R$ 288, teórico; só o jogo 6 difere: 12 x 1X, sem efeito). Erros dos dois: 2, 11, 12 e 13. Rateio oficial (Caixa, 23/12): arrecadação R$ 5.328.586; **14 = 6 apostas × R$ 653.566,80**; 13 = 218 × R$ 1.344,36. Ninguém dos nossos premiado. Vovô ainda não lido |

Calibração 1280 (de sessão anterior; **não reproduzível pelo banco**, porque os arquivos de cartões e apurações de 1275–1280 não estão no repositório): mercado puro log loss 0,901 · ajustado 0,879 · taxas-base 1,104. Diferença do ajuste (−0,02) é ruído com 14 jogos.

Aprendizados do 1280 (ver `apuracoes/loteca-1280-apuracao.md`):
1. Aplicar sempre a regra do par-moeda (gap < 2 p.p.).
2. Jogos de três vias (X e 2 a ≤ 3 p.p.) são candidatos naturais a triplo.
3. Marcar "zebra com evidência" no registro e medir se falha mais que o mercado prevê.
4. Registrar tag "rotação/poupança" por jogo.
5. Notícia posterior às cotas tem valor — coletar odds depois dos relacionados.
6. Registrar o sinal "tendência de empate" da Vovoteca como fonte.
7. Não mudar o método por um concurso.

## Estrutura do repositório

```
relatorios/     relatório pré-concurso por concurso (formato A–H)
cartoes/        cartões efetivamente apostados (print do app → tabela)
apuracoes/      resultados, comparação entre cartões, calibração, aprendizados
radares/        notícias e adendos entre o relatório e o prazo
metodologia/    estudos-2026-11-05.md (estudos); o protocolo completo está em docs/protocolo-v1.md
scripts/        loteca_model.py (modelo), banco.py (banco + avaliação), loteca_<N>.py
dados/          jogos.csv e cartoes.csv — banco de dados de todos os concursos
volante/        loteca-volante.html: o volante único de todos os concursos (artifact "Loteca Volante")
```

## Skill da rotina semanal (desde 08/11/2026)

- `.claude/skills/loteca-semanal/SKILL.md`: a ordem do trabalho (identificar, coletar, modelo, painel, estrutura, registrar, apurar). Pedido do João: um painel de agentes de personalidades diferentes.
- ⚠️ **Painel numérico DESLIGADO em 17/11/2026** (decisão do João, depois da revisão de 7 IAs): fica só a coleta de notícias e escalações. O texto abaixo é registro do que existia.
- **Painel em modo sombra (até o 1283):** 5 agentes independentes (notícias, motivação, contrário à multidão, cético, estatístico), sem conversar entre si. Cada um grava ajustes em p.p. (máx. ±7, motivo e fonte obrigatórios) com `python3 scripts/painel.py registrar <N> arquivo.json`, antes dos jogos. `agregar` mostra a média em log-odds contra o mercado; `avaliar` mede o Brier pareado depois.
- **O painel não entra no cartão** até 30 concursos apurados, ganho de Brier positivo com |t| > 2, mantido em duas revisões. 2.000 agentes foram descartados: mesmo modelo, mesmos dados, erros que andam juntos, e conversa entre eles converge para o consenso.
- Dados em `dados/painel.csv`. Testes em `tests/test_painel.py`.

## Volante único (desde 07/11/2026)

- **Link:** https://claude.ai/artifact/84RVAJmgSc5LekDHmNAGyi. **Um só artefato para todos os concursos:** o seletor no topo troca o concurso. Não criar artefato novo por concurso (pedido do João).
- **Código:** `volante/loteca-volante.html`. Para mudar a página, editar esse arquivo, republicar no mesmo link e commitar.
- **Dados ficam no banco do artefato** (ArtifactData), não no HTML. Concurso novo = gravar documentos, não republicar a página:
  - `concursos/<N>`: `numero`, `dataJogos`, `prazo`, `premioEstimado`, `status`; opcionais `radar` (ranking, blindados, sobrevivencia) e `sugestoes` (`principal`, `estruturas`).
  - `jogos/<N>-<nn>`: `concurso`, `n`, `mandante`, `visitante`, `p1/px/p2` e `m1/mx/m2` **em %** (mercado e multidão), `resultado` (`"1"`/`"X"`/`"2"`/null), `tags`; ficha: `quando`, `competicao`, `classificacao`, `fontes[]`, `odds`, `enquetes[]`, `sofascore`, `desfalques{mandante,visitante}`, `tabela`, `forma`, `defesa`, `elenco`, `h2h`, `clima`, `contexto`, `noticias[]`, `video_vovo`.
  - `cartoes/<N>-<autor>`: `autor` (`joao`/`claude`), `estrutura`, `custo`, `p14`, `p13` (fração), `marcas` (`{"1":"2","6":"1X2",...}`), `premio`. Os acertos são calculados pela página contra `resultado`.
  - `historico/<N>`: concursos antigos sem jogo a jogo (1275–1280).
- **Abas:** Volante (modelo da Caixa: cor = faixa do mercado, negrito e contorno = favorito), Volante do Claude, Histórico, Radar de zebras, Ao vivo (lançar 1/X/2) e Rateio (estimativa com a enquete; 14 = 26,95% da arrecadação, líquido).
- **Volante antigo do 1281** (https://claude.ai/artifact/U4b47XSpVuLCggZDkW62ni): fichas já migradas. Ainda guarda a coleção **"sentimentos"** (leitura do João), que **não** foi migrada. Só apagar com o OK do João sobre esses dados.

Convenção de nomes: `loteca-<concurso>-<tipo>.md` e `loteca_<concurso>.py`.

## Fluxo semanal

1. Identificar o concurso, os 14 jogos, datas, horários e prazo (Vovoteca, BNLData, Caixa).
2. Coletar odds (com horário e fonte) e notícias de desfalques/rotação.
3. Copiar o último `scripts/loteca_<N>.py`, atualizar `JOGOS`, `ODDS`, `AJ`, `TAGS` e rodar com `--registrar` (grava em `dados/jogos.csv`).
4. Escrever `relatorios/loteca-<N>-relatorio.md` no formato A–H.
5. Perto do fechamento: rodar `scripts/fronteira.py <N>` e escolher a estrutura junto com ele (teto R$ 600, sem estruturas dominadas).
6. Após a aposta: `cartoes/loteca-<N>-cartao-apostado.md` com P(14), P(≥13) e E[#13].
7. Após os jogos: lançar os resultados no volante (aba Ao vivo grava `resultado` em `jogos/<N>-<nn>`; os acertos dos cartões saem sozinhos) e o prêmio em `cartoes/<N>-<autor>`; `banco.registrar_resultados(N, {...})`, `banco.registrar_cartao(...)` com acertos/prêmio, rodar `python3 scripts/banco.py` e escrever `apuracoes/loteca-<N>-apuracao.md`.
8. Commit por etapa, com mensagem clara (ex.: `relatorio 1281`, `cartao apostado 1281`, `apuracao 1281`).

## Contrato anti-tilt (pedido do João em 05/11/2026: "eu tenho emoções, você não")

Regras definidas **antes** dos resultados, para o Claude cobrar quando a emoção pesar:
- Depois de concurso ruim (ou bom), **não** aumentar orçamento, **não** trocar de estratégia no mesmo dia e **não** "ir na zebra" sem os critérios de evidência.
- Mudança de método só numa **revisão programada a cada 10 concursos**, com dados do `dados/` e `python3 scripts/banco.py`. Nunca por um concurso isolado.
- Se o João pedir para quebrar uma regra, o Claude mostra o número que a regra protege (custo, P(14) por real, histórico) e pergunta de novo. A decisão final é dele, mas registrada no relatório.
- O próprio Claude também tem vieses: tende a concordar, a construir narrativas e a errar contas. Toda conclusão precisa de dado no banco, não de história.

## Protocolo versão 1 (aprovado em 17/11/2026, vale desde o 1284)
- Texto completo em `docs/protocolo-v1.md`; a revisão das 7 IAs está em `docs/resposta-as-ias.md`.
- **Hipótese nula:** o método não tem vantagem sobre o mercado. 30 concursos só detectam efeito grande (medido: `python3 scripts/poder_amostra.py`).
- **Sem teto anual** (decisão do João); o Diário do volante mostra gasto acumulado e perda esperada.
- **Regra de parada: o Claude avisa.** Em toda revisão de 10 concursos, mostrar gasto, prêmios e se algo bateu a referência. Avisar de forma explícita se, aos 30, a previsão de ganhadores não bater a conta simples, se a aposta subir depois de perda ou se o gasto pesar no orçamento dele.
- **Estudo do rateio** (M0/M1/M2, só medição): primeiro passo é medir quantos concursos antigos têm cotação para os 14 jogos.
- "Público inflado" e "valor escondido" contam como **um sinal só**. Guardar também os sinais rejeitados.

## Proibições

- Não inventar estatísticas, odds, fontes, palpites ou lesões.
- Não escolher zebra por pagar mais ou por ser impopular.
- Não ajustar o método retroativamente para justificar resultado conhecido.
- Não passar do teto do orçamento sem autorização.
- Não contornar sites que bloqueiam acesso automatizado.

## Sábado após o fechamento (desde o 1291)
- Gravar no volante a parcial de `<concurso>-PLACAR.png` do Vovoteca (`m1/mx/m2` e `enquetes`): sem ela a aba Rateio não mostra as apostas vivas.
- Pedido do João (26/12/2026): agendar conferências do placar cerca de 20 min após o fim dos jogos e lançar o resultado oficial no volante.

## Identidade visual das peças do João: "Manhã no Aterro" (pedido em 01/01/2027)
- `#12355B` texto e títulos · `#4FA3D9` apoio · `#F5A623` destaque (com texto `#12355B`) · `#F3E9DA` areia · fundo branco.
- **Não usar vermelho e preto** nas peças dele.
- Contraste: `#4FA3D9` sobre branco é fraco para texto pequeno; usar só em fundo, linha ou detalhe.
