---
name: radar-zebras
description: Identifica, pontua e ranqueia quais favoritos do concurso têm maior risco real de tropeçar (Empate ou Zebra), cruzando Alavancagem de Quebra (Mercado vs. Multidão), linha de gols (Under/Over), gatilhos de desgaste/necessidade e perfil tático/arbitragem.
---

# Radar de Zebras (/radar-zebras), do João Marcos, 05/11/2026

Execute este roteiro para escanear os jogos em que há um favorito claro nas enquetes ($P_{\text{multidão}} \ge 55\%$) e descobrir **quais zebras realmente podem sair** neste concurso e **quais favoritos são blindados** (onde cercar é desperdício de duplo).

**Regras do projeto (CLAUDE.md) que valem aqui:**
- Não inventar dado. Sem fonte: `[PENDENTE NA COLETA]`.
- $P_{\text{mercado}}$ = média das fontes de `FONTES` (sem margem); $P_{\text{multidão}}$ = `MULTIDAO` (enquetes ponderadas pelos votos), em `scripts/loteca_<N>.py`.
- O **score de fragilidade** e as classificações são **análise e tag para o banco**, não ajuste de probabilidade. Probabilidade só muda por notícia confirmada pós-odds (máx. ±7 p.p.).
- Percentuais como "o duplo no X captura 65–75% das quebras" devem ser **calculados no jogo**: fração da quebra no empate = P(X) ÷ (P(X) + P(azarão)).
- Linha de gols: buscar no Kalshi (`api.elections.kalshi.com/trade-api/v2`, séries `*TOTAL`) ou em prévias com fonte; sem dado, `[PENDENTE NA COLETA]`.

## Passo 1: Filtro matemático da quebra
Para todo jogo com favorito popular ($P_{\text{multidão}} \ge 55\%$):
1. Calcule a **probabilidade real de quebra ($P_{\text{quebra\_merc}}$):**
   $$P_{\text{quebra\_merc}} = 100\% - P_{\text{mercado}}(\text{Favorito}) = P_{\text{mercado}}(X) + P_{\text{mercado}}(\text{Azarão})$$
2. Calcule a **quebra na multidão ($P_{\text{quebra\_mult}}$):**
   $$P_{\text{quebra\_mult}} = 100\% - P_{\text{multidão}}(\text{Favorito})$$
3. Calcule a **alavancagem de quebra ($\text{Lev}_{\text{quebra}}$):**
   $$\text{Lev}_{\text{quebra}} = \frac{P_{\text{quebra\_merc}}}{P_{\text{quebra\_mult}}}$$

### Classificação base
- **🛡️ Favorito blindado:** $P_{\text{mercado}}(\text{Fav}) \ge 75\%$ e sem gatilho grave pós-odds. **Ação:** cravar seco. Proibido gastar duplo aqui.
- **🎭 Falso favorito (armadilha de manada):** $P_{\text{multidão}}(\text{Fav}) \ge 60\%$, mas $P_{\text{mercado}}(\text{Fav}) \le 48\%$. **Ação:** não é zebra para o mercado; o tropeço já é o resultado mais provável ($P_{\text{quebra\_merc}} \ge 52\%$). Cercar é obrigatório, ou ir contra a manada.
- **⚡ Candidato a zebra real:** $P_{\text{mercado}}(\text{Fav})$ entre $50\%$ e $72\%$ com $\text{Lev}_{\text{quebra}} \ge 1{,}35$. Avança para o teste de gatilhos do Passo 2.

## Passo 2: Os 5 gatilhos de fragilidade (por que o favorito cai?)
Avalie cada **candidato a zebra real** e cada **falso favorito** nos 5 gatilhos abaixo, somando os pontos de risco correspondentes (sempre com fato e fonte):
1. **Placar curto / Under (+2):** a linha de gols do mercado é baixa (*Under 2.25* ou *Under 2.0*), ou o azarão tem defesa sólida ou retranca histórica. Em jogo de poucos gols, a variância favorece o `0x0`, o `1x1` ou o `0x1` em bola parada.
2. **Assimetria de Galhos B + C (+2):** favorito com desgaste severo (viagem longa, jogo de copa na semana, time misto ou reserva) contra um azarão com necessidade máxima (fuga do Z4, decisão de vaga, semana limpa de treino).
3. **Armadilha tática, o "favorito que não sabe propor" (+2):** o favorito tem DNA reativo (joga por transição e contra-ataque), mas a partida exige que ele proponha o jogo contra duas linhas de quatro fechadas.
4. **Fricção de raízes e campo (+1):** tags hostis ao time mais técnico: `#gramado_pesado`, `#gramado_ruim`, `#chuva_forte`, `#calor_extremo`, `#altitude` ou `#tabu_longo`.
5. **Arbitragem niveladora ou de caos (+1):** `#arbitro_picotador` (média alta de faltas, que trava o ritmo do favorito) ou árbitro com média alta de vermelhos ou pênaltis (aumenta a chance de um evento extremo que destrói a odd pré-jogo).

## Passo 3: Anatomia do tropeço (onde a zebra mora?)
Para não queimar triplo onde um duplo resolve, classifique o perfil da quebra de cada candidato:
- **🕸️ Zebra de amarrar (tropeço no `X`):**
  - *Condição:* $P_{\text{mercado}}(X) \ge 26\%$, jogo com tendência *Under* e azarão com baixo poder de fogo.
  - *Como cercar:* **duplo fechado no empate (`1X` ou `X2`)**. Informe a fração da quebra capturada, P(X) ÷ P(quebra).
- **🗡️ Zebra de estocada (perigo na coluna do azarão):**
  - *Condição:* azarão joga em casa apoiado pela torcida, ou tem contra-ataque rápido contra a defesa alta ou reserva do favorito ($P_{\text{mercado}}(\text{Azarão}) \ge 20\%$).
  - *Como cercar:* se o orçamento permitir, **triplo (`1X2`)**. Se precisar economizar, **duplo na zebra** (`X2` / `1X`, excluindo o favorito) quando $\text{Lev}_{\text{quebra}} \ge 2{,}0$, ou **duplo aberto (`12`)** em jogo de *Over* (mata-mata aberto).

## Passo 4: Ranking final, "qual pode sair?"
Entregue o diagnóstico do concurso em três blocos:

### 1. 🎯 Top alvos de quebra (ordenados por risco e alavancagem)
Os **3 a 4 favoritos mais vulneráveis** do concurso, em ranking:
- **`#1 [Jogo X: Mandante x Visitante]`, favorito analisado: [Time]**
  - **Números:** mercado `[Fav X% | Quebra Y%]` vs. multidão `[Fav Z% | Quebra W%]` → **$\text{Lev}_{\text{quebra}}$: `[N,NNx]`**
  - **Score de fragilidade:** `[X/8 pontos]`, com os gatilhos ativados, cada um com fato e fonte.
  - **Onde o tropeço mora:** `🕸️ No empate (X)` ou `🗡️ Na coluna da zebra (1/2)`.
  - **Recomendação para o cartão (🍎 Fruto):** ex.: *cercar com duplo `1X` no cartão principal; testar `X` seco num cartão secundário de tiro curto.*

### 2. 🛡️ Favoritos blindados (economize seus duplos)
Os favoritos com mais de 65% na multidão que têm sustentação real no mercado e nenhum gatilho forte de quebra. Uma linha por jogo dizendo por que eles devem ir **secos**.

### 3. 📊 Probabilidade acumulada de sobrevivência
A probabilidade combinada de **todos os favoritos populares vencerem juntos** ($\prod P_{\text{mercado}}(\text{Fav}_i)$) e o **número esperado de tropeços** no grupo ($\sum (1 - P_{\text{mercado}}(\text{Fav}_i))$). Ex.: *"nos 6 favoritos acima de 60% nas enquetes, a chance de todos baterem juntos é de 8,4%; o valor esperado é de 2,1 tropeços nesse grupo"*.
