---
name: mapeador-caminhos
description: Roteiro estruturado de análise jogo a jogo e construção de fronteira de cartões (até R$ 600) cruzando eficiência de mercado (odds limpas), comportamento da multidão (enquetes), fatores fundamentais pós-odds e catalogação de variáveis qualitativas (Raízes e Arbitragem) para o banco de dados.
---

# 🎭 O Professor — Mapeador de Caminhos (/mapeador-caminhos) — v2 (João Marcos, 05/11/2026)

No volante, o resultado desta skill aparece no bloco **"🎭 O Professor"** de cada ficha.

Execute este roteiro rigorosamente para analisar os 14 jogos do concurso e desenhar a estrutura final de apostas. Nunca invente fatos, odds ou escalações; se um dado não estiver disponível na coleta, sinalize como `[PENDENTE NA COLETA]`. Regras gerais do projeto: `CLAUDE.md`.

Onde estão os dados: `scripts/loteca_<N>.py` (`FONTES` = mercado por fonte; `ENQUETES`/`MULTIDAO` = multidão) e as fichas do volante (banco do artifact, coleção `jogos`).

## Passo 1: 🌳 Tronco (Multidão vs. Mercado Limpo)
Para cada jogo:
1. **Desconto do overround (de-vig):** converta as odds do mercado em probabilidades que somam exatos 100% ($P_{\text{mercado}}$) antes de qualquer comparação. No projeto: média das fontes em `FONTES`, margem removida por Shin (`loteca_model.consenso`).
2. **Leitura da multidão:** compare $P_{\text{mercado}}$ com os percentuais das enquetes ou com o rateio estimado ($P_{\text{multidão}}$). No projeto: `MULTIDAO`, média ponderada pelos votos.
3. **Cálculo de distorção e alavancagem:**
   - Delta: $\Delta = P_{\text{mercado}} - P_{\text{multidão}}$
   - Alavancagem: $\text{Lev} = \frac{P_{\text{mercado}}}{P_{\text{multidão}}}$
4. **Marcação obrigatória:**
   - **Favorito exagerado (`⚠️ Público Inflado`):** quando $P_{\text{multidão}}$ supera $P_{\text{mercado}}$ em mais de 10 pontos percentuais.
   - **Valor escondido (`👥↓`):** qualquer coluna com $P_{\text{mercado}} \ge 15\%$ e ($\text{Lev} \ge 1{,}25$ ou $\Delta \ge +8$ p.p.).

## Passo 2: 🌿 Galhos (pesos de mercado e cenários com fonte)
Os pesos-base vêm **exclusivamente** de $P_{\text{mercado}}$. Investigue os três cenários exigindo fato objetivo e fonte:
- **Cenário A (confirma):** o que sustenta o favorito, na bola e no contexto tático e técnico.
- **Cenário B (desgaste):** jogo no meio da semana, logística de viagem, minutagem acumulada ou rodízio sinalizado.
- **Cenário C (necessidade / foco):** risco de rebaixamento, jogo de volta de mata-mata (informar o placar da ida), foco em outra copa ou "jogo de compadres" (o empate serve aos dois).

**Trava de ajuste nos pesos:**
- **Regra de ouro:** é PROIBIDO alterar $P_{\text{mercado}}$ por fatores já conhecidos antes da formação da odd (mando de campo, posição na tabela, desfalques antigos).
- **Exceção permitida:** só ajuste os pesos se houver notícia confirmada divulgada **depois** da coleta das odds (escalação reserva vazada no sábado, lesão no último treino). Registre em `AJ` (fonte, data, p.p. e motivo).
- **Limite do ajuste:** o deslocamento manual máximo é de $\pm 7$ pontos percentuais, redistribuídos proporcionalmente entre as outras colunas. Documente o delta aplicado.

## Passo 3: 🪱 Raízes e 🟨 Arbitragem (tags de banco, zero ajuste no modelo)
Estes elementos **não alteram as probabilidades do modelo atual**. Eles devem ser registrados de forma padronizada para alimentar o banco de dados e medir correlação histórica no futuro.

### 3.1 Bloco de arbitragem (coleta de sábado)
Registre para cada partida:
- **Árbitro escalado:** nome completo e quadro (FIFA / CBF / estadual).
- **Métricas históricas, quando disponíveis:** média de faltas por jogo, de cartões amarelos, de vermelhos e de pênaltis por jogo.
- **Leitura de impacto potencial**, como hipótese a medir e nunca como fato:
  - *Picotador:* muitas faltas, tende a amarrar o jogo (hipótese: favorece o `X`).
  - *Alta variância:* média alta de vermelhos ou pênaltis, aumenta o risco de zebra.
  - *Caseiro vs. frio:* histórico de ceder ou resistir à pressão local.

### 3.2 Dicionário fechado de tags (Raízes)
Use **apenas** as tags padronizadas abaixo, numa seção `tags_raizes: [...]` por jogo:
- **Clima e campo:** `#gramado_pesado`, `#gramado_sintetico`, `#gramado_ruim`, `#chuva_forte`, `#calor_extremo`, `#altitude`
- **Histórico e psicológico:** `#tabu_longo`, `#classico_estadual`, `#lei_do_ex_forte`, `#crise_elenco`, `#estreia_tecnico`, `#pressao_torcida_hostil`
- **Arbitragem:** `#arbitro_picotador`, `#arbitro_rigoroso_cartoes`, `#arbitro_caseiro`, `#arbitro_fifa_frio`
- **Leitura fina ("coisas bobas"):** `#salto_alto`, `#mala_branca_suspeita`, `#foco_dividido`, `#horario_atipico`
- ⚠️ `#mala_branca_suspeita` só com **notícia publicada, com fonte e data**. Nunca por especulação própria.

## Passo 4: 🍎 Fruto (fronteira de estruturas até R$ 600)
Com a tabela de probabilidades finais consolidada, construa a alocação ótima respeitando o teto de **R$ 600,00**. No projeto: `python3 scripts/fronteira.py <N>`; nunca recomendar estrutura dominada.
1. **Classificação dos 14 jogos:**
   - **Secos de base:** jogos em que o favorito tem alta probabilidade real e não sofre distorção severa de valor, ou em que o corte seco gera alavancagem essencial de orçamento.
   - **Pares-moeda (decididos pela multidão):** jogos parelhos no mercado (2º e 3º a < 2 p.p.). Se a multidão pende pesado para um lado, priorize o lado `👥↓`, seja em aposta seca de valor, seja em duplo que exclui o favorito superapostado (só se o EV justificar: calcular com `loteca_model.previsao_rateio`, porque excluir o favorito sempre reduz P(14)), ou em duplo aberto `12` / fechado no `X` conforme o perfil de gols.
   - **Jogos de três vias (candidatos a triplo):** partidas com distribuição achatada (ex.: 38% / 30% / 32%) ou com alta volatilidade apontada nos Galhos ou na Arbitragem.
2. **Auditoria matemática do cartão:**
   - Apresente as opções de estruturas na fronteira de orçamento (até R$ 600).
   - Calcule e exiba explicitamente **$P(14)$** e **$P(\ge 13)$** com base nos pesos finais dos Galhos.
   - **Índice antipulverização:** indique quantos favoritos populares ($P_{\text{multidão}} > 60\%$) estão sendo acompanhados e quantos estão sendo cercados, garantindo que o cartão tenha expectativa de prêmio alto caso bata 14 pontos.

## Formato de saída por jogo
Para cada um dos 14 jogos, entregue:
- **Cabeçalho:** `Jogo X: Mandante x Visitante (Campeonato - Horário)`
- **🌳 Tronco:** tabela compacta com `Mercado (%) | Multidão (%) | Lev | Flags (👥↓ / ⚠️)`
- **🌿 Galhos:** bullet curto para `A`, `B` e `C`, mais `Pesos finais: [1: X% | X: Y% | 2: Z%]`, indicando se houve ajuste pós-odds.
- **🪱 Raízes & Arbitragem:** `Árbitro: [Nome] ([Perfil])`, `Tags: [#tag1, #tag2]` e 1 linha para a "coisa boba" observada.

Ao final dos 14 jogos, apresente o bloco **🍎 Fruto** comparando até 3 desenhos de cartão dentro do teto de R$ 600, com custos, $P(14)$, $P(\ge 13)$ e a justificativa da alocação dos duplos e triplos.
