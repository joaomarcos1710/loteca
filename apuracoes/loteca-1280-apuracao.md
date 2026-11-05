# Loteca 1280 — Apuração

Placares informados pelo João Marcos (04/11 e 05/11; jogos 10–14 por print de app de resultados, 05/11 16h42). Não conferidos na Caixa.

| # | Jogo | Placar | Res. | Prob. modelo do resultado | Cartão apostado | A recomendada | A c/ 1X em 11-12 | B (5 triplos) | A da pesquisa | Melhor 2T+4D do modelo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | São Paulo x Corinthians | 0x0 | X | 31% | 1X ✅ | 1X ✅ | 1X ✅ | 1X2 ✅ | 1X ✅ | 1X2 ✅ |
| 2 | Athletico x Vasco | 1x3 | 2 | 27% | 12 ✅ | 12 ✅ | 12 ✅ | 1X2 ✅ | 1 ❌ | 1X2 ✅ |
| 3 | Flamengo x Grêmio | 3x1 | 1 | 83% | 1 ✅ | 1 ✅ | 1 ✅ | 1 ✅ | 1 ✅ | 1 ✅ |
| 4 | Dortmund x Betis | 2x1 | 1 | 56% | 1 ✅ | 1 ✅ | 1 ✅ | 1 ✅ | 1 ✅ | 1 ✅ |
| 5 | Lens x Como | 1x9 | 2 | 44% | 12 ✅ | 12 ✅ | 12 ✅ | 1X2 ✅ | 2 ✅ | 12 ✅ |
| 6 | Porto x Napoli | 4x1 | 1 | 47% | 12 ✅ | 12 ✅ | 12 ✅ | 1X2 ✅ | 1 ✅ | 12 ✅ |
| 7 | Leipzig x Man City | 2x3 | 2 | 60% | 2 ✅ | 2 ✅ | 2 ✅ | 2 ✅ | X2 ✅ | 2 ✅ |
| 8 | Slavia x Arsenal | 1x2 | 2 | 74% | 2 ✅ | 2 ✅ | 2 ✅ | 2 ✅ | 2 ✅ | 2 ✅ |
| 9 | Botafogo x Atlético-MG | 1x0 | 1 | 57% | 1 ✅ | 1 ✅ | 1 ✅ | 1 ✅ | 1X ✅ | 1 ✅ |
| 10 | Milan x Ferencváros | 0x2 | 2 | 12% | 1 ❌ | 1 ❌ | 1 ❌ | 1 ❌ | 1X ❌ | 1 ❌ |
| 11 | Anderlecht x Salzburg | 2x0 | 1 | 51% | 1X2 ✅ | 12 ✅ | 1X ✅ | 1 ✅ | 1X ✅ | 12 ✅ |
| 12 | Palace x Hoffenheim | 1x1 | X | 24% | 1X2 ✅ | 12 ❌ | 1X ✅ | 1X2 ✅ | 1X ✅ | 12 ❌ |
| 13 | Real Sociedad x Lyon | 1x1 | X | 24% | 1 ❌ | 1 ❌ | 1 ❌ | 1 ❌ | 1 ❌ | 1 ❌ |
| 14 | Sparta x Bournemouth | 1x3 | 2 | 63% | 2 ✅ | 2 ✅ | 2 ✅ | 2 ✅ | 2 ✅ | 2 ✅ |
| | **Acertos** | | | | **12** | **11** | **12** | **12** | **11** | **11** |
| | **Custo** | | | | R$ 288 | R$ 128 | R$ 128 | R$ 486 | R$ 128 | R$ 288 |

**Cartão apostado: 12 acertos. Sem premiação.** Nenhuma estrutura analisada chegaria a 13 (todas tinham 10 e 13 secos no 1).

## Calibração do 1280 (14 jogos)

| Modelo | Log loss | Brier | Favorito acertou |
|---|---|---|---|
| Shin puro (cotas 02/11) | 0,901 | 0,518 | 9/14 |
| Ajustado por notícia (02/11) | 0,879 | 0,505 | 9/14 |
| Atualizado 04/11 | 0,882 | 0,507 | 9/14 |
| Taxas-base 45/26/29 | 1,104 | 0,673 | 5/14 |

Ajustes melhoraram o log loss em 0,02 (jogo 9 ajudou, jogo 10 também na direção certa). Diferença pequena demais para conclusão com 14 jogos.

## Leitura

- **Triplos em 11 e 12 (escolha do João) foram melhores que a alternativa do modelo** (triplos em 1 e 2, duplo 12 no jogo 12): 12 contra 11 acertos.
- **Par 1X nos jogos 11/12** teria feito 12; o par 12 recomendado fez 11. Resultado isolado.
- **Jogo 10**: zebra nº 1 do relatório aconteceu pela via de 12% (vitória do Ferencváros). Duplo 1X também erraria.
- **Jogo 13**: empate (24%), apontado pela Vovoteca como "tendência de empate". X e 2 estavam a 1 p.p.
- **Resultados de baixa probabilidade (<35%)**: 5 (jogos 1, 2, 10, 12, 13). Cartão apostado cobriu 3.
- **Empates**: 3 em 14 (21%), abaixo de ~23% do mercado.

## Aprendizados (processo, não resultado)

1. **Erro de protocolo meu:** a metodologia v2 (passo 6) manda decidir o par por evidência ou por menor concentração com a multidão quando 2º e 3º resultado estão a < 2 p.p. Nos jogos 11 e 12 (gap 1–3 p.p.) recomendei o par do modelo (12) sem aplicar a regra. Corrigir: aplicar o passo 6 sempre e registrar a decisão.
2. **Jogos de três vias (X e 2 a ≤ 3 p.p.) são candidatos naturais a triplo**: duplo exige acertar a moeda; triplo elimina a escolha. O otimizador valoriza só a probabilidade somada e trata 1-3 p.p. como diferença real. Registrar nos próximos concursos o desempenho de "pares-moeda" para medir.
3. **Zebra com evidência sem cobertura:** jogo 10 cumpriu 2 critérios do protocolo (baixas confirmadas + campanha do visitante) e ficou seco. Criar marcação "zebra com evidência" no registro e medir, ao longo dos concursos, se esses jogos falham mais que o mercado prevê. Só então decidir cobrir.
4. **Rotação/poupança como variável:** 2 favoritos com rotação conhecida (Milan, e o Galo como visitante poupado). Resultado: 1 zebra (Milan perdeu), 1 confirmação (Galo perdeu). Registrar tag "rotação" por jogo.
5. **Notícia posterior às cotas tem valor:** jogo 9 (ajuste +8 p.p.) acertou. Manter coleta de odds depois das notícias de relacionados (geralmente véspera).
6. **Sinal "tendência de empate" da Vovoteca:** 1 acerto (13) em 2 (Botafogo venceu). Registrar como fonte no histórico.
7. **Estrutura recorrente do João (2 triplos + 4 duplos, R$ 288):** usada no 1279 e 1280. Se virar padrão, oficializar como Estratégia C (requer autorização, regra de orçamento do projeto) e otimizar para ela desde o início.
8. **Não mudar o método por um concurso.** Amostra: 1 concurso com calibração calculada. Meta: 30 concursos antes de qualquer conclusão (metodologia v2, seção 7).

## Histórico do cartão próprio
- 1279: 8 acertos (144 comb.).
- 1280: 12 acertos (144 comb.).

## Pendente
- Rateio oficial da Caixa (ganhadores de 14 e 13, acumulado). Em 05/11 16h45 ainda não publicado. Referência: 1279 teve 5 ganhadores de 14 com R$ 106,9 mil cada (Tribuna de Jundiaí, MixVale).
