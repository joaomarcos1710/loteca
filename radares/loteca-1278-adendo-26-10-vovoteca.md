# Loteca 1278 — adendo 26/10 (tarde): dados da Vovoteca

Fonte: capturas de tela da vovoteca.com enviadas pelo João (26/10, 14h40). Não acessei o site direto.

## 1. O que cada imagem traz
| Imagem | Conteúdo | Uso |
|---|---|---|
| Vovoenquete 1278 | Votos por resultado, 819 votos | **Proxy da multidão para estimar rateio** (primeira vez que temos dados neste concurso) |
| Bolsa "mercado londrino" 25/10 | Probabilidades e cotas médias | Segunda leitura do mercado. Bate com a Guia (25/10) até 1 p.p., exceto Milan (57% contra 60%). **Não é fonte independente**: vem do mesmo mercado de câmbio |
| Analisando a bolsa 1278 | Opinião do blog: "odd final 4.669", melhores secos, surpresas | Opinião, não evidência |
| Planilha desempenho | **É do concurso 1277** (Barcelona x Real, Inter x Botafogo...) | Não serve para o 1278 |

Erro na bolsa: no jogo 14 a tabela diz 16/24/69, o que soma 109. As cotas 5,50/3,75/1,58, sem margem, dão cerca de 17/25/59. O 69% é erro de digitação.

## 2. Mercado x galera (mercado = Guia 26/10 08h29)
| # | Jogo | Mercado 1/X/2 | Galera 1/X/2 | Resultado subestimado pela galera (mercado ÷ galera) |
|---|---|---|---|---|
| 1 | Santos x Palmeiras | 32/28/40 | 19/27/54 | Santos ×1,7 |
| 2 | Flu x Inter | 52/26/22 | 70/22/8 | Inter ×2,9 |
| 3 | Bragantino x Chape | 76/15/9 | 83/14/2 | Chape ×3,7 |
| 4 | Milan x Bologna | 60/23/17 | 84/13/3 | Bologna ×5,6; X ×1,8 |
| 5 | Parma x Udinese | 32/30/38 | 39/47/14 | Udinese ×2,6 |
| 6 | Venezia x Inter | 11/16/73 | 9/14/77 | — |
| 7 | City x Brighton | 58/22/20 | 82/13/5 | Brighton ×4,1; X ×1,7 |
| 8 | Fulham x Palace | 53/23/24 | 41/39/20 | Fulham ×1,3 |
| 9 | Sunderland x Brentford | 25/26/49 | 28/41/31 | Brentford ×1,6 |
| 10 | Monza x Napoli | 23/23/54 | 14/21/65 | Monza ×1,6 |
| 11 | Bournemouth x Villa | 43/26/31 | 29/29/42 | Bournemouth ×1,5 |
| 12 | Bahia x São Paulo | 48/26/26 | 68/24/8 | São Paulo ×3,1 |
| 13 | Remo x Botafogo | 34/27/39 | 29/36/35 | — (galera exagera no X) |
| 14 | Genoa x Juventus | 17/25/58 | 12/19/69 | Genoa ×1,5; X ×1,3 |

A galera concentra mais que o mercado nos favoritos de nome (Milan, City, Flu, Bahia, Bragantino, Palmeiras). Ela também exagera no empate dos jogos 5, 8, 9 e 13.

## 3. Índice de rateio
Hipótese: o número de ganhadores é proporcional à fração da galera que marcou a combinação. Com jogos independentes, o valor esperado relativo de um cartão é proporcional a Π_i Σ_(resultados cobertos) p_mercado/q_galera. O índice só serve para **desempate** (metodologia v2 §5.6). Maximizar só esse índice gera cartões de zebra com P(14) próxima de zero.

| Cartão A | P(14) base | Pior cenário | Índice de rateio |
|---|---|---|---|
| Manhã: J2 seco 1, J9 X2, J12 1X | 0,252% | 0,136% | 1,0 |
| J2 1X, J9 seco 2, J12 1X (relatório de 25/10) | 0,247% | 0,131% | 1,8 |
| **J2 1X, J9 seco 2, J12 12 (recomendado)** | 0,247% | 0,132% | **3,8** |
| B (5 triplos) | 0,817% | 0,424% | 6,1 (custa 3,8× mais) |

Leitura:
- **6º duplo, J2 ou J9:** a diferença de P(14) é de 2%, um empate técnico. Pela regra da menor concentração, volta o J2. O duplo 1X do J2 cobre o empate, e a vitória do Inter tem só 8% da galera. Já o X2 do J9 cobre exatamente os resultados que a galera mais marca (72%).
- **J12, X ou São Paulo:** os dois têm 26% na Guia; na Vovoteca, 28% contra 26%. São Paulo tem 8% da galera, contra 24% do X. Troca para **12**. Custo: −0,008 p.p. de P(14) no cenário empate ×1,15. Ganho: rateio ×2,1.
- **J5:** o duplo 12 já inclui a Udinese (38% no mercado, 14% na galera). Fica.
- **J1:** a galera põe 54% no Palmeiras. O duplo 12 cobre o Santos, que a galera subestima. Fica.

## 4. Sugestões do blog (opinião; passadas pelo filtro)
- "Melhores surpresas": vitória do Palace (mercado 24%, galera 20%), empate em Milan x Bologna (23% contra 13%), empate em Genoa x Juve (25% contra 19%). Nenhuma cumpre 2 critérios. O empate do Milan é o mais interessante para rateio, mas um duplo 1X no J4 não entra entre os 5 melhores conjuntos de A por P(14). Sem cobertura.
- "Melhores secos": Bragantino, Inter e Juventus. Coincide com os secos do nosso cartão.
- "Odd final 4.669 (< 5 mil)": pelo critério do blog, o concurso deve ter muitos ganhadores. Isso é coerente com a galera concentrada em favoritos e reforça usar o rateio como desempate.

## 5. Cartão A recomendado (R$ 128), atualizado 26/10 tarde
1 **12** · 2 **1X** · 3 1 · 4 1 · 5 **12** · 6 2 · 7 1 · 8 1 · 9 2 · 10 2 · 11 **12** · 12 **12** · 13 **12** · 14 2
P(14) 0,247% (1 em 405). P(≥13) 2,2%.

Cartão B: sem mudança (triplos 1, 5, 11, 12, 13).

## 6. Limitações
- A enquete tem 819 leitores da Vovoteca, que não representam necessariamente todos os apostadores. Votos com duplos ou triplos não são separados.
- O índice de rateio ignora a nossa própria aposta no denominador, o prêmio de 13 e o acumulado.
- Os dados vieram de capturas de tela, lidas visualmente.
