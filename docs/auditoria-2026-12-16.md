# Auditoria do projeto Loteca — 16/12/2026

**Escopo:** branch `claude/stoic-lamport-hr0hze` (PR #1, 356 commits, concursos 1281–1289). A `main` ainda está no 1280 e não tem nada disso.
**Legenda:** **[fato]** = conferido nos arquivos ou em fonte externa citada · **[estimativa]** = conta minha, com premissa · **[proposta]** = depende do seu sim.

## Correções, em ordem de prioridade

| # | Prioridade | O quê | Situação |
|---|---|---|---|
| 1 | Alta | Código do recibo do 1289 público (repo virou público) | [proposta] tirar dos arquivos atuais; parar de gravar recibo |
| 2 | Alta | Tirar o fator **×6** da previsão de ganhadores | [proposta] trocar por faixa empírica (abaixo) |
| 3 | Alta | Conferência automática antes de gravar resultado e acertos | [proposta] `conferir.py` |
| 4 | Média | Duas fontes de verdade (repo × banco do artefato) | [proposta] repo como fonte única |
| 5 | Média | Lacunas nos dados (1281, 1282, 1289, histórico) | [proposta] completar |
| 6 | Média | `premio_esperado` desconta IR do acumulado | [proposta] corrigir com teste |
| 7 | Média | A validação não mede o que o projeto diz medir | [proposta] mudar a pergunta |
| 8 | Baixa | Código copiado por concurso; lógica duplicada em Python e JS | [proposta] refatorar aos poucos |
| — | Feito | 3 scripts quebravam; 7 testes novos do núcleo | **corrigido neste PR** |

---

## 1. Segredos e dados pessoais (repo público desde hoje)

Varredura dos 359 commits de todas as branches (padrões de token GitHub/OpenAI/Anthropic/AWS/Google, `.env`, chaves, senhas, e-mails, CPF, telefone, imagens).

- **[fato] Nenhum segredo.** Nenhuma chave, token, senha ou `.env`. O `.gitignore` já tira `*.json`, `dados/raw/` e `dados/fd/` (o football-data nunca foi commitado).
- **[fato] Código do recibo do 1289** em `dados/cartoes.csv:20` (commit `2a55afe`), com data e hora da compra. O cartão fez 11, sem prêmio. Risco real hoje: baixo. Risco do hábito: um cartão premiado com o recibo publicado pode virar alvo.
- **[fato] Seu Gmail** é o autor do primeiro commit (`e0cad71`, feito pelo site do GitHub). Os demais usam o e-mail protegido do GitHub ou o do Claude.
- **[fato] Público por escolha sua:** gasto por concurso, saldo acumulado (≈ −R$ 2,4 mil após o 1288), bolão com colegas (sem nomes) e o "contrato anti-tilt" (`CLAUDE.md`). Links de artefato do claude.ai aparecem, mas só abrem para quem tem acesso.

**Proposta:** remover o código do recibo dos arquivos atuais e registrar só "apostado em DD/MM" daqui pra frente. Tirar do **histórico** exige reescrever todos os commits (force-push); não recomendo para um bilhete sem prêmio. Nada disso foi feito sem o seu sim.

## 2. O fator ×6

**[fato] De onde veio:** `scripts/vivas.py:38` e `volante/loteca-volante.html:1260`. No 1280, a conta por independência (cada aposta marca cada jogo com a frequência da enquete) deu 0,17 ganhador de 14 e 8 de 13; saíram 1 e 54. Daí "≈ ×6". **Um concurso.**

**[fato] Teste com os concursos que temos** (resultado real + enquete do repo + arrecadação oficial; razão = real ÷ previsto pela independência, **condicionado ao resultado que saiu**):

| Concurso | Previsto 14 | Real 14 | Razão 14 | Previsto 13 | Real 13 | Razão 13 |
|---|---|---|---|---|---|---|
| 1282 | 6,6 | 162 | **24** | 166 | 2.703 | 16 |
| 1283 | 29,8 | 33 | **1,1** | 510 | 849 | 1,7 |
| 1284 | 107 | 111 | **1,0** | 3.576 | 5.810 | 1,6 |
| 1285 | 0,01 | 0 | — | 0,7 | 0 | — |
| 1286 | 1.070 | 1.328 | **1,2** | 13.348 | 19.000 | 1,4 |
| 1287 | 0,05 | 0 | — | 3,1 | 6 | 1,9 |
| 1288 | 0,00 | 0 | — | 0,3 | 0 | — |
| 1289 | sem enquete no repo | 0 | — | — | 13 | — |

(1282 usa a arrecadação de R$ 1.734.498 da apuração; 1289: 0 com 14 e 13 × R$ 9.377,62, [BNLData, 14/12](https://bnldata.com.br/loteca-acumula-nenhuma-aposta-acertou-os-14-resultados-do-concurso-1289/).)

**Leitura:**
- **[fato]** Em 3 dos 4 concursos com ganhador de 14, a conta **sem ajuste** acertou (razão 1,0 a 1,2). O 13 fica 1,4 a 1,9 acima, de forma estável.
- **[fato]** O ×6 errou para cima em todos esses três, e no 1289 a faixa do volante (5 a 11 ganhadores de 14) falhou: saiu 0. O modelo bruto dava ~33% de acumular, e acumulou.
- **[fato]** 1282 é a exceção (×24). Tem cauda pesada: às vezes a enquete do Vovoteca não representa quem aposta (bolões de lotérica concentram favoritos).
- **[estimativa]** A maior parte do erro da previsão **antes** dos jogos vem de não saber o resultado, não da correlação. É isso que fez o 1286 errar ~37× (12 de 14 favoritos).

**Proposta:** apagar o ×6. Mostrar o modelo bruto (com a simulação dos resultados que já existe) e uma faixa empírica: multiplicador de **1 (mediana)** a **24 (pior caso visto)** para o 14 e **≈ 1,6** para o 13, recalculados a cada concurso a partir de uma tabela `dados/calibracao_rateio.csv` (concurso, previsto, real). Com 4 pontos isso ainda é ordem de grandeza; o ganho é parar de usar um número que já se mostrou errado.

## 3. Integridade dos dados

**[fato] O que bate:** em `dados/jogos.csv` o placar sempre confere com o 1/X/2 (112 jogos), não há jogo duplicado e as probabilidades de mercado somam 1. Em `dados/cartoes.csv`, recalculei acertos, combinações e custo de todos os 17 cartões apurados a partir das marcações: **todos conferem**. O jogo 11 do 1289 está certo no repo (Palace 2x1 United, [Al Jazeera, 13/12](https://www.aljazeera.com/sports/2026/12/13/crystal-palace-beat-manchester-united-2-1-in-premier-league-relegation-spar)); a inversão da sessão anterior aconteceu no volante, não no CSV.

**[fato] Lacunas:**
- **1281:** previsões gravadas, **sem nenhum resultado** em `jogos.csv` e sem apuração. Os cartões de 1281 e 1282 não estão em `cartoes.csv`.
- **1289:** os 3 cartões estão sem acertos e prêmio (pela conta: você 11, Claude 10, Bancada 11). Rateio oficial não registrado. Sem enquete em `scripts/loteca_1289.py` (`ENQUETES = []`), embora o volante mostre a multidão: o dado só existe no banco do artefato.
- **`dados/historico_loteca.csv`** vai só até o 1284 e pula 1281 e 1282.
- **1283:** `p14` vazio nos dois cartões (o `banco.py` mostra "P14 0,00%", que é falso).
- **1288:** o cartão "joao" é teórico (não apostado), na mesma tabela dos apostados. Não há campo que separe.

**[fato] Onde falta conferência automática:** `banco.registrar_resultados` (`scripts/banco.py:110`) grava qualquer placar digitado, sem comparar com a Caixa. A aba "Ao vivo" do volante também. Os acertos dos cartões no `cartoes.csv` são digitados à mão.

**Limitação desta auditoria:** a API da Caixa (`servicebus2.caixa.gov.br`) é bloqueada a partir deste ambiente, então não comparei os 14 jogos do 1289 com a fonte oficial; conferi o jogo 11 e o rateio por imprensa.

**Proposta (`scripts/conferir.py <N>`):** baixar o JSON da Caixa com o `historico.baixar` que já existe; comparar mandante, visitante, ordem e placar com `jogos.csv`; calcular os acertos de cada cartão pelas marcações; recusar gravar (código de saída ≠ 0) se algo divergir. Rodar antes de todo commit de apuração.

## 4. Duas fontes de verdade

**[fato]** Parte dos dados vive no banco do artefato "Loteca Volante" (multidão do 1289, resultados lançados no "Ao vivo", prêmios), e parte no repo. Não há exportação de um para o outro. Foi assim que o jogo 11 entrou invertido num lugar e certo no outro.

**Proposta:** o repo vira a fonte única; o volante só lê. Um script exporta o banco do artefato para CSV a cada apuração, e o `conferir.py` compara os dois.

## 5. Cálculo do prêmio esperado

**[fato]** `premio_esperado` soma o acumulado ao fundo (`scripts/loteca_model.py:505`) e depois desconta 30% de IR do total (`:518`). No 1286 a Caixa pagou o acumulado do 1285 **inteiro** mais 26,95% da arrecadação ("bate ao centavo", `apuracoes/loteca-1286-apuracao.md`). Então o modelo subestima o prêmio quando há acumulado grande (1290: R$ 2,49 mi acumulados).

**[fato]** A leitura de que "26,95% = 38,5% menos IR" não fecha: no 1286 cada ganhador levou R$ 1.842, abaixo da isenção, e ainda assim o 14 foi 26,95%. E no 1288 o fundo do 13 **sem ganhador** foi 3,85%, não 5,5%. O 13 aparece como 5,5% (1284, 1286) ou 3,85% (1287, 1288) sem regra clara.

**Proposta:** corrigir o acumulado (somar fora do desconto) com um teste que reproduza o 1286, e confirmar a divisão no regulamento oficial antes de mexer no resto.

## 6. Validação estatística

**[fato]** 8 concursos com resultado (1282–1289), 112 jogos; meta do protocolo: 30.

| Previsão | Log loss | Jogos |
|---|---|---|
| Mercado (consenso Shin) | **0,939** | 112 |
| "Modelo" (Shin + AJ) | 0,939 | 112 |
| Taxas-base 45/26/29 | 1,072 | 112 |
| Mercado, mesmos jogos da enquete | **0,929** | 98 |
| Multidão (VovoEnquete) | 0,968 | 98 |

- **[fato]** O "modelo" é **idêntico** ao mercado: o ajuste por notícia é zero desde o 1284. A hipótese "o método tem vantagem sobre o mercado" não pode ser testada por log loss, porque não existe previsão própria.
- **[fato]** O mercado ganhou da multidão em 4 de 7 concursos; diferença média 0,039 por jogo, t = −0,84. Não é significativo.
- **[fato]** Calibração do favorito razoável dentro do ruído; empates 31 observados × 25,3 previstos (≈ 1,3 desvio-padrão).
- **[fato] Testes existentes:** antes deste PR, só `tests/test_historico.py` e `tests/test_painel.py` (24 testes). Nada testava o núcleo (`loteca_model.py`), o otimizador ou o rateio.

**[estimativa] O que dá para medir de verdade:** onde o projeto pode ganhar não é na probabilidade (é o mercado), é na **escolha da estrutura** e no **rateio** (evitar dividir prêmio com a multidão). As métricas certas são: (a) P(14) prevista × acertos reais dos cartões, somados ao longo dos concursos; (b) previsão de ganhadores (item 2) × real; (c) prêmio recebido × prêmio esperado. Só (b) tem dados suficientes para virar número hoje.

**Proposta:** reescrever o item 6 do método no `CLAUDE.md` com essa pergunta e incluir as métricas (a)–(c) no `banco.py`.

## 7. Código

- **[fato] Corrigido neste PR (testado):**
  - `scripts/sugestoes.py` e `scripts/vivas.py` quebravam com `TypeError` quando a enquete ainda não saiu (1289). Agora usam `loteca_model.multidao_em_fracao`, que devolve `None`; o `vivas.py` avisa e sai.
  - `scripts/poder_amostra.py` quebrava sem os dados do football-data (que ficam fora do git). Agora avisa e sai.
  - `tests/test_modelo.py`: 7 testes novos (enquete ausente/incompleta, P(14), custo, regra das combinações de 13, tabela de estruturas, Shin). Total: 31 testes passando.
- **[fato] Organização:** um script por concurso (`loteca_1281.py` … `loteca_1289.py`) com o mesmo código copiado 9 vezes (`_multidao`, `checar_fontes`, `--registrar`). A lógica do rateio ao vivo existe duas vezes, em `scripts/vivas.py` e no JavaScript do volante, e as duas têm o ×6. `banco.py` imprime uma "estratégia" por texto livre do CSV, o que gera uma linha por cartão em vez de agrupar.
- **[proposta]** Um `concursos/<N>.json` com os dados (jogos, fontes, enquetes) e um único `rodar.py <N>`. Fazer isso depois dos itens 1 a 5, sem pressa.

## Fontes externas consultadas (16/12/2026)
- BNLData, rateio do 1289: https://bnldata.com.br/loteca-acumula-nenhuma-aposta-acertou-os-14-resultados-do-concurso-1289/
- Al Jazeera, Crystal Palace 2x1 Manchester United (13/12): https://www.aljazeera.com/sports/2026/12/13/crystal-palace-beat-manchester-united-2-1-in-premier-league-relegation-spar
