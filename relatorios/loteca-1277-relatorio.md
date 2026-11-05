# Loteca 1277 — relatório semanal (sex 23/10/2026, coleta ~10h–11h BRT)

Script: `loteca_1277.py` (mesma metodologia do 1275: mercado sem margem, jogos independentes, R$ 2,00 por combinação, otimização exaustiva).

## A. Resumo
- Concurso 1277, jogos sáb 24/10 e dom 25/10. Prazo: **sáb 24/10 15h** (Guia da Loteria/BNLData; Vovoteca diz 15h30). Caixa não consultada direto: apostar até 14h por segurança.
- Prêmio estimado: R$ 850 mil (Guia/Vovoteca). 1276 acumulou (1 aposta com 13, R$ 39.883,69; arrecadação R$ 1.035.940). 1275 teve 56 apostas com 14 (R$ 25.316,94 cada), segundo BNLData.
- Preço: R$ 2,00 por combinação (tabela do Guia: 6 duplos = R$ 128; 5 triplos = R$ 486). Não conferido no app da Caixa.
- Fontes de probabilidade: mercado sem margem do Guia da Loteria (23/10 08h00) e odds médias do Guia (22/10 08h28) — **mesma origem, não independentes**. Fonte independente só para jogos 8 e 11 (modelo ValorFinal, 18/10, sem lesões). Palpites publicados: Guia e Vovoteca (matriz em imagem, não lida).
- Fatores de incerteza: ressaca de mata-mata (Palmeiras classificado nos pênaltis 21/10; Fluminense e Vasco eliminados 21/10 e 20/10); Vini Jr. suspenso no clássico; 3 jogos de Série B quase empatados.

## B. Tabela dos 14 jogos
Prob. = mercado 23/10 sem margem (%). [F] fato confirmado; [O] opinião.

| # | Jogo | 1 / X / 2 | Guia (palpite) | Classificação | Principal risco | Recomendado (B) | Justificativa |
|---|---|---|---|---|---|---|---|
| 1 | Barcelona x Real Madrid (dom 17h) | 60 / 16 / 24 | 1X | Favorito vulnerável | Vitória do Real (24%) | 1 | Vini suspenso [F, RFEF 14/10]; Barça perdeu 4x2 do PSG (20/10). Duplo só vale x1,40 |
| 2 | Inter x Botafogo (sáb 16h30) | 49 / 25 / 26 | 1X | Favorito vulnerável | X ou 2 (51% somados) | 1 | Inter sem goleiro Matheus Cunha, Mercado, Villagra, Vitinho [Guia, não conferido]; cota do Inter caiu 53→49% |
| 3 | Mirassol x São Paulo (sáb 16h30) | 41 / 29 / 30 | 1X | Jogo equilibrado | qualquer | **1X2** | 3 resultados ≥29% |
| 4 | Vitória x Athletico (sáb 16h30) | 37 / 29 / 34 | 12 | Jogo equilibrado | qualquer | **1X2** | Renê (artilheiro) suspenso [Guia] |
| 5 | Atlético-GO x Novorizontino (sáb 16h30) | 37 / 29 / 34 | 1X | Jogo equilibrado | qualquer | **1X2** | Disputa de acesso, sem favorito |
| 6 | São Bernardo x Vila Nova (sáb 16h30) | 33 / 31 / 36 | X2 | Alta incerteza | qualquer | **1X2** | Jogo mais aberto da rodada |
| 7 | Palmeiras x Bragantino (sáb 18h30) | 63 / 21 / 16 | 1 | Favorito vulnerável | Empate (21%) | 1 | 3 dias após 90 min + pênaltis; Piquerez e Andreas suspensos [Guia]; galera 94% no 1 |
| 8 | Vasco x Corinthians (sáb 18h30) | 58 / 24 / 19 | 1X | Favorito vulnerável / possível zebra | Vitória do Corinthians | 1 | ValorFinal dá 44,5/25/30: diverge 11 p.p. no visitante |
| 9 | CRB x Londrina (sáb 18h30) | 72 / 18 / 10 | 1 | Favorito forte | Empate | 1 | Londrina no Z-4, 3V em 17 fora |
| 10 | Chapecoense x Fluminense (sáb 19h30) | 22 / 26 / 53 | 2 | Favorito vulnerável | Empate | 2 | Flu eliminado 21/10; John Kennedy (lesão) e Savarino (suspenso) fora [Guia] |
| 11 | Santos x Bahia (sáb 21h) | 50 / 25 / 25 | 1X | Favorito vulnerável / possível zebra | Vitória do Bahia | 1 | ValorFinal 40,7/25,7/33,6; Bahia sem Jean Lucas e Román Gómez [Guia] |
| 12 | Athletic x Getafe (dom 10h) | 62 / 23 / 16 | 1 | Favorito forte | Empate | 1 | Getafe 0 pontos fora |
| 13 | Lecce x Juventus (dom 14h) | 12 / 23 / 66 | X2 | Favorito forte | Empate | 2 | Juve jogou quinta (Rennes); Lecce sem Coulibaly |
| 14 | Celta x Betis (dom 12h15) | 32 / 28 / 41 | 1X | Jogo equilibrado | qualquer | **1X2** | Ambos jogaram Europa no meio da semana |

## C. Zebras
**Nenhuma candidata cumpre 2 dos 4 critérios do protocolo.** Ranking das mais próximas:
1. **Corinthians (jogo 8), ~19% mercado / ~30% ValorFinal.** Critério 1 (divergência ≥3 p.p.) cumprido. Contra: Corinthians com 10 jogos sem vencer [Guia]; ValorFinal é de 18/10 e ignora desfalques. Vasco eliminado na terça (ressaca possível, não medida). 1 de 4.
2. **Bahia (jogo 11), ~25% / ~34% ValorFinal.** Critério 1 cumprido; mas as notícias enfraquecem o Bahia (2 suspensos), não o Santos. 1 de 4. Galera só 7% no Bahia: se sair, derruba muitos cartões.
3. **Empate em Chapecoense x Fluminense (jogo 10), ~26%.** Critério 2 cumprido (desfalques do Flu + eliminação); sem divergência de modelo nem movimento de odds (52,2→52,5%). 1 de 4.
4. **Real Madrid (jogo 1), ~24%.** Só popularidade (galera 10% vs mercado 24%). Vini suspenso joga contra a zebra. 0 de 4: sem evidência.

## D. Onde a cobertura rende mais (fator sobre P14)
| Jogo | Top | Top 2 | Seco→duplo | Seco→triplo |
|---|---|---|---|---|
| 4, 5 | 37% | 71% | x1,92 | x2,70 |
| 6 | 36% | 69% | x1,92 | x2,78 |
| 14 | 41% | 72% | x1,78 | x2,46 |
| 3 | 41% | 71% | x1,73 | x2,44 |
| 2 | 49% | 75% | x1,53 | x2,04 |
| 11 | 50% | 75% | x1,50 | x2,00 |
| 10 | 53% | 78% | x1,49 | x1,91 |
| 8 | 57% | 81% | x1,41 | x1,74 |
| 1 | 60% | 84% | x1,40 | x1,67 |
| 9 (pior) | 72% | 90% | x1,25 | x1,39 |

## E. Estratégias (cenário base, independência)
| | Combinações | Custo | P14 | P≥13 | P14 por R$ 100 mil |
|---|---|---|---|---|---|
| **A: 6 duplos** | 64 | R$ 128 | 0,22% (1 em 454) | 1,9% | 1,72 |
| **B: 5 triplos** | 243 | R$ 486 | 0,81% (1 em 124) | 6,0% | 1,66 |
| ref. 6D+1T (fora do teto atual) | 192 | R$ 384 | 0,48% | 3,7% | 1,25 |
| ref. 3T+3D (fora do teto atual) | 216 | R$ 432 | 0,63% | 4,8% | 1,47 |

- **Concurso favorável ao B**: há 5 jogos com os três resultados ≥28% (3, 4, 5, 6, 14). Triplo neles multiplica P14 por 2,4–2,8 cada. Isso é raro; no 1275 havia menos jogos tão abertos.
- A e B empatam em P14 por real (1,72 vs 1,66). A escolha é de tamanho de risco, não de eficiência.
- B é **robusto**: mesmos 5 triplos nos 4 cenários (mercado 23/10, Shin 22/10, empate x1,15, ValorFinal nos jogos 8/11).
- A é **instável**: o 6º duplo oscila entre jogo 2, 11 (1X ou 12) e 10 (X2) com diferença <3% em P14. Com ValorFinal, o duplo do 2 vai para 11 (1/2).

## F. Cartões
**B (recomendado se você adotar B), R$ 486, 243 combinações:**
1: 1 · 2: 1 · 3: 1X2 · 4: 1X2 · 5: 1X2 · 6: 1X2 · 7: 1 · 8: 1 · 9: 1 · 10: 2 · 11: 1 · 12: 1 · 13: 2 · 14: 1X2

**A, R$ 128, 64 combinações:**
1: 1 · 2: 1/2 · 3: 1/2 · 4: 1/2 · 5: 1/2 · 6: 1/2 · 7: 1 · 8: 1 · 9: 1 · 10: 2 · 11: 1 · 12: 1 · 13: 2 · 14: 1/2
(Alternativa praticamente equivalente: trocar o duplo do 2 por 11: 1/X. Nos jogos 3–6 e 14, 1/2 vs 1X/X2 é quase moeda: diferenças de 1–3 p.p.)

## G. Justificativa e exclusões
- Triplos (B) nos 5 jogos sem favorito: cobrir tudo onde o seco acertaria ≤41%.
- Secos excluídos de maior risco: jogo 2 (X+2 = 51%), 11 (50%), 10 (47%), 8 (43%), 1 (40%). O produto dos 9 secos é ~0,8%: é ali que o cartão cai.
- Em A, duplos 1/2 excluem o empate em jogos onde ele tem 28–31%: é a maior fragilidade da estrutura (cenário empate x1,15 derruba A para 0,13%).

## H. Fontes e limitações
- Guia da Loteria — programação/prazo/preço: https://www.guiadaloteria.com.br/loteca (consulta 23/10)
- Guia — favoritos e probabilidades (atualiz. 23/10 08h00): https://www.guiadaloteria.com.br/blog/loteca/favoritos
- Guia — palpites, odds, desfalques (atualiz. 22/10 08h28): https://www.guiadaloteria.com.br/blog/loteca/palpites
- Vovoteca 1277 (rateio 1276, previsão R$ 850 mil; bolsa e matriz só em imagem): https://vovoteca.com/2026/10/21/loteca-1277-fsbolsa-loteca-prognosticos-boloes-oficiais-lotericas/
- BNLData 1276 (56 ganhadores no 1275): https://bnldata.com.br/?p=189403
- ValorFinal Vasco x Corinthians / Santos x Bahia (18/10): https://valorfinal.com.br/brasileirao/2026/jogos/vasco-x-corinthians · https://valorfinal.com.br/brasileirao/2026/jogos/santos-x-bahia
- Palmeiras 0(5)x(3)1 Flu: https://www.palmeiras.com.br/noticias/palmeiras-elimina-fluminense-nos-penaltis-e-chega-a-final-da-libertadores-pela-oitava-vez/
- Vasco 1x3 Boca: https://www.oliberal.com/esportes/leo-jardim-falha-no-fim-boca-juniors-vira-no-agregado-e-vasco-da-adeus-a-sul-americana-1.1184949
- Vini suspenso no clássico: https://aljazeera.com/sports/2026/10/14/real-madrids-vinicius-banned-for-clasico-after-hair-pull-red-card

Limitações:
- Menos de 3 fontes independentes de probabilidade em 12 dos 14 jogos (só Guia). Desfalques dos jogos 2, 4, 7, 10, 11, 13 vêm do Guia e não foram conferidos em imprensa.
- Resultados de quinta (Juventus x Rennes, Celtic x Celta, Getafe x Lugano) não encontrados.
- Independência entre jogos é hipótese frágil.
- Rateio: o cartão B segue o favorito da galera em todos os 9 secos. Se os favoritos saírem, o prêmio será muito dividido (1275: 56 ganhadores, R$ 25 mil cada). O teste de estresse da metodologia v2 (média 0,6 ganhador) foi contrariado no 1275; não há modelo de rateio calibrado.
- Retorno esperado da Loteca não está demonstrado como positivo.
- Conflito de orçamento: memória do projeto registra "6 duplos + 1 triplo ou 5 triplos"; a instrução atual diz "6 duplos ou 5 triplos". Segui a instrução atual.
