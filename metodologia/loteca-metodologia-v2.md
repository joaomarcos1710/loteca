# Metodologia Loteca v2: auditoria do concurso 1275 e protocolo para os próximos

Data: 12/10/2026. Estado: versão inicial, **sem validação histórica**. Script reproduzível: `loteca_modelo.py`.

## 0. Três tipos de número (não misturar)

| Tipo | O que é | Exemplo |
|---|---|---|
| **Estimado pelo modelo** | Sai das odds e das premissas abaixo | P(14) = 0,43% |
| **Real desconhecido** | A probabilidade verdadeira; só se estima com muitos concursos | Quanto o mercado erra em empates |
| **Observado** | Resultado ou prêmio que já aconteceu (aqui, vindo de matérias de imprensa, não conferido na Caixa) | 47 apostas com 13 acertos no 1268 |

## 1. Premissas e fórmulas

- P1. Probabilidades 1/X/2 = odds médias de 12/10 com a margem da casa removida (método de Shin como base; proporcional e potência como comparação).
- P2. Jogos independentes.
- P3. Preço: R$ 2,00 por combinação simples (aposta mínima = 1 duplo = R$ 4,00).
- P4. Premiação: 55% da arrecadação; desse valor, 70% para 14 acertos, 10% para 13, 10% acumulam para 14 acertos nos concursos final 0/5 e 10% para os especiais.

```
C_i   = soma das probabilidades dos resultados cobertos no jogo i   (triplo: C = 1)
P14   = Π C_i
P≥13  = P14 · (1 + Σ (1 − C_i) / C_i)          (no máximo 1 jogo fora da cobertura)
E[#apostas com 13] = P14 · [ Σ (k_i − 1) + Σ k_i (1 − C_i) / C_i ]    (k_i = nº de resultados cobertos)
custo = 3^t · 2^d · R$ 2,00
```

Num duplo, cobrir os dois resultados mais prováveis maximiza P14 e P≥13 para qualquer conjunto de jogos (as duas métricas só crescem com C_i). Por isso a escolha do **par** só fica em aberto quando a diferença é pequena, e aí a decisão deve vir de evidência, não de palpite.

## 2. Auditoria do relatório do 1275

| # | Item | Veredito | Evidência |
|---|---|---|---|
| 1 | P(14): A = 1 em 230, B = 1 em 189 | **Reproduzível, mas com entrada ruim** | Usei percentuais inteiros da Vovoteca. Com odds brutas: Shin A 1 em 230 / B 1 em 187; proporcional A 1 em 282 / B 1 em 228; potência A 1 em 210 / B 1 em 170. Só a escolha do método de normalização move A de 1 em 210 a 1 em 282. |
| 2 | "Os percentuais são só as cotas convertidas" | **Corrigido** | Não dá para reproduzir a tabela com um único método. Real x Sevilla: Vovoteca 77/13/10; Shin 77,8/14,3/7,9; proporcional 75,3/15,4/9,3. Método não divulgado. Margem média das odds: 8,1% (7,0% a 9,3%). |
| 3 | Probabilidades como estimativa confiável | **Não validado** | Remover margem exige premissa (viés favorito-azarão). Sem histórico de odds por concurso, não há como medir calibração. |
| 4 | Comparação com aposta aleatória (1 em 24.911) | **Conta certa, comparação fraca** | 192 / 3^14 = 1 em 24.911, independente das odds. Mas é um adversário fácil. Contra a heurística "cobrir os 7 jogos mais equilibrados", a otimização exaustiva dá o mesmo volante (1 em 230): ganho de otimizar = zero neste concurso. |
| 5 | Custo A = R$ 384, B = R$ 486 | **Confirmado, com ressalva** | 192 e 243 combinações a R$ 2,00. A página da Caixa se contradiz (cita R$ 2,00 e R$ 3,00 na seção de probabilidade; a tabela de preços e a aposta mínima de R$ 4,00 batem com R$ 2,00 por combinação). Conferir no app antes de apostar. |
| 6 | Premiação | **Parte confirmada, parte errada** | 55% bruto e 70/10/10/10 batem com o concurso 1268: arrecadação de R$ 1.821.690 × 5,5% = R$ 100.193 = 47 × R$ 2.131,76. Meu "~43%" estava errado, e "80% do bruto" para 14 acertos também: o pote de 14 em final 5 soma acumulados de concursos anteriores e rolagens, valores que só a Caixa divulga. |
| 7 | Ponto de equilíbrio de R$ 88 mil / R$ 92 mil | **Corrigido** | Considerava só 14 acertos, sem rateio e sem prêmio de 13. Fórmula correta na seção 6. |
| 8 | "Valor esperado negativo por construção" | **Retirado** | A média dos apostadores perde 45%, mas isso não determina o valor esperado de uma estrutura específica. Também não demonstrei valor esperado positivo. Hoje é indeterminado. |
| 9 | Cobertura de empates | **Sustentada pelo modelo, frágil à premissa** | Excluir o empate de 5 duplos (1, 6, 9, 11, 13): chance de pelo menos um empate nesses jogos = 79,5%. Incluir empates nos duplos 1, 9 e 13 reduz P14 de 0,426% para 0,312% (−27%). Só passa a compensar com empates cerca de 30% acima do mercado (a virada fica entre ×1,15 e ×1,30). Observado: 17 empates em 56 jogos (30,4%) contra 25,0% do modelo, erro-padrão ~5,9 p.p.: **inconclusivo**. |
| 10 | Duplo 1/X no jogo 10 "como hedge" | **Não sustentado** | 1/2 = 71,8% contra 1/X = 70,4%: diferença de 1,4 p.p., empate técnico. O "hedge" foi argumento meu, não dado. |
| 11 | Prazo "sábado 15h" | **Corrigido** | Página da Caixa: sábado 14h. Vovoteca: 15h. Usar 14h até confirmar no app. |
| 12 | Calendário como vantagem | **Retirado** | Calendário é público e já está nas cotas. O que o mercado ainda não sabe é escalação, lesão e poupança anunciada. |

**Não podem ser validados com os dados de hoje:** o nível absoluto de P(14) e P(≥13); o valor esperado; se empates estão subestimados; se alguma zebra tem vantagem real.

### Teste de estresse do nível absoluto

Se cada combinação da multidão fosse sorteada pela distribuição do mercado, o 1275 teria cerca de 2,2 acertadores de 14 pontos. Nos 5 concursos que consegui consultar (1250, 1261, 1262, 1263, 1268) a média foi 0,6. A amostra é pequena e os concursos são diferentes, então não prova nada, mas sugere que o nível absoluto do modelo pode estar otimista. Um corte de 1/3 em P(14) levaria o ponto de equilíbrio só pelos 14 acertos para cerca de R$ 270 mil (A).

## 3. Resultados recalculados (Shin, jogos independentes)

| Estrutura | Combinações | Custo | P(14) | P(≥13) | P(14) por R$ 100 mil |
|---|---|---|---|---|---|
| 3 triplos + 2 duplos | 108 | R$ 216 | 1 em 342 | 2,68% | 1,35 |
| 2 triplos + 4 duplos | 144 | R$ 288 | 1 em 277 | 3,09% | 1,26 |
| 4 triplos + 1 duplo | 162 | R$ 324 | 1 em 250 | 3,52% | 1,24 |
| **A: 1 triplo + 6 duplos** | 192 | R$ 384 | 1 em 230 | 3,48% | 1,13 |
| 3 triplos + 3 duplos | 216 | R$ 432 | 1 em 199 | 4,11% | 1,17 |
| **B: 5 triplos** | 243 | R$ 486 | 1 em 187 | 4,53% | 1,10 |
| 8 duplos (acima do teto) | 256 | R$ 512 | 1 em 193 | 3,89% | 1,01 |

- A fronteira mostra retorno decrescente: cada real a mais compra menos probabilidade. **3 triplos + 3 duplos (R$ 432) tem mais P(14) por real que A e B** e cabe no orçamento.
- Dentro do teto de R$ 486, B é o que maximiza P(14); dentro de R$ 384, é A.
- Jogos escolhidos pelo otimizador (Shin): A = triplo no 4, duplos 1, 6, 9, 10, 11, 13; B = triplos 1, 4, 6, 11, 13; 3t+3d = triplos 4, 10, 11, duplos 1, 6, 13.

### Sensibilidade (volantes propostos antes, P(14))

| Cenário | A | B |
|---|---|---|
| Proporcional arredondado (Vovoteca) | 0,428% | 0,528% |
| Proporcional sem arredondar | 0,348% | 0,438% |
| Potência | 0,466% | 0,588% |
| Shin (base) | 0,426% | 0,536% |
| Shin com empate ×1,15 | 0,281% | 0,392% |
| Shin com empate ×1,30 | 0,188% | 0,289% |
| Shin encolhido 20% para taxas-base 45/26/29 (premissa não verificada) | 0,287% | 0,336% |

A estrutura ótima é estável nos cenários de normalização e no encolhimento; só muda com empate ×1,30 (em A, o triplo passa do jogo 4 para o 6 e o duplo do 6 vira duplo do 4).

## 4. Zebras: protocolo

Zebra não é "resultado improvável". É situação em que a probabilidade de um resultado (empate ou visitante, em geral) está **subestimada** pelo mercado. Uma zebra vira **candidata** só se cumprir pelo menos 2 destes critérios, todos registrados com fonte, data e hora:

1. **Divergência quantificada**: estimativa própria ou consenso difere do mercado (Shin) em ≥ 3 p.p. no X ou no visitante.
2. **Notícia confirmada** (clube, escalação oficial ou fonte confiável) que enfraquece o favorito: titular absoluto fora, poupança declarada, time misto.
3. **Contexto estrutural medido**: histórico recente do confronto ou da equipe (empates e gols em casa/fora) que sustenta a divergência, com tamanho de amostra informado.
4. **Movimento de odds** entre duas coletas na mesma direção da notícia.

Sem isso, o resultado improvável fica classificado como **"sem evidência"** e não recebe cobertura extra. Quando a notícia só acrescenta contexto e não muda a probabilidade em pelo menos 2 p.p., registrar como "sem impacto relevante". Os limites (3 p.p., 2 p.p.) são valores iniciais para calibrar com o histórico.

### Status do 1275 (12/10, 23h)

| Jogo | Shin 1/X/2 (%) | Consenso/blog Vovoteca | Evidência nova | Status |
|---|---|---|---|---|
| 1 Bahia x Flamengo | 33,0 / 27,4 / 39,5 | n/d | nenhuma | sem evidência |
| 2 Botafogo x Chapecoense | 68,1 / 19,8 / 12,1 | "melhor seco" | nenhuma | sem evidência |
| 3 Atlético-MG x Coritiba | 66,9 / 21,2 / 11,9 | "melhor seco" | nenhuma | sem evidência |
| 4 Athletico x Palmeiras | 33,0 / 28,6 / 38,5 | n/d | comentário de leitor: 15 jogos invicto em casa (9V 6E), **não verificado** | pendente de verificação |
| 5 São Paulo x Vasco | 44,3 / 26,1 / 29,7 | n/d | nenhuma | sem evidência |
| 6 Leeds x Man. United | 38,9 / 25,3 / 35,8 | cita empate como surpresa | empate implícito 25,3%, igual à média (25,0%) | sem evidência |
| 7 Forest x Arsenal | 14,4 / 25,2 / 60,4 | cita empate como surpresa | idem (25,2%) | sem evidência |
| 8 Milan x Atalanta | 52,5 / 26,1 / 21,4 | cita vitória da Atalanta | nenhuma | sem evidência |
| 9 Grêmio x Cruzeiro | 29,2 / 27,8 / 43,0 | n/d | Cruzeiro perdeu 2x4 para o Bragantino (12/10, à noite); cotas anteriores ao jogo | atualizar odds |
| 10 Fluminense x Santos | 42,2 / 28,2 / 29,6 | "maior tendência de empate" | empate implícito 28,2%, mesmo nível dos jogos 1, 4, 9, 11, 13 (27,4% a 28,6%) | sinal fraco |
| 11 Vila Nova x Novorizontino | 32,8 / 28,5 / 38,7 | n/d | nenhuma | sem evidência |
| 12 Juventus x Lazio | 59,3 / 24,2 / 16,5 | n/d | nenhuma | sem evidência |
| 13 Remo x Bragantino | 32,4 / 26,9 / 40,7 | n/d | Bragantino venceu o Cruzeiro por 4x2 (12/10) | atualizar odds |
| 14 Real Madrid x Sevilla | 77,8 / 14,3 / 7,9 | "melhor seco" | nenhuma | sem evidência |

Conclusão: **nenhuma zebra candidata com evidência hoje.** O consenso que consegui consultar é a coluna "analisando a bolsa" da própria Vovoteca (um único site); não encontrei palpites independentes publicados para o 1275. **Não tenho estimativa própria independente**: tentei obter ratings Elo para os 5 jogos europeus, mas a fonte bloqueou o acesso automatizado e não contornei. O item 3 do seu pedido (estimativa própria fundamentada em dados esportivos) fica **pendente**.

Notícias: nada novo além de dois comentários de leitores do blog (12/10, 21:45 e 23:04). As próximas execuções diárias de pesquisa começam amanhã às 6h47.

## 5. Escolha de coberturas: protocolo

1. Coletar odds (com horário e casa) → probabilidades por Shin; registrar também proporcional e potência.
2. Aplicar ajustes só com os critérios da seção 4; cada ajuste fica registrado com fonte, valor e motivo.
3. Enumerar todas as estruturas com custo ≤ teto (inclui estruturas intermediárias, não só A e B).
4. Para cada estrutura, calcular P(14), P(≥13) e E[#13] em pelo menos 3 cenários: base (Shin), potência e empate ×1,15.
5. Escolher a estrutura por **pior caso entre os cenários** (maximin) e desempatar por P(14) por real. Se a diferença entre duas estruturas for menor que a incerteza entre cenários, preferir a mais barata.
6. Em duplos, cobrir os dois resultados mais prováveis na estimativa final, **sem excluir o empate por regra**. Se o 2º e o 3º resultado ficarem a menos de 2 p.p., o par é decidido por evidência (seção 4); se não houver, aceitar que é moeda e escolher pelo critério de menor concentração com a multidão (seção 6).
7. Relatar sempre o custo de oportunidade de cada duplo (tabela do script, seção 7).

## 6. Valor financeiro: três objetivos distintos

| Objetivo | Métrica | Quando muda a decisão |
|---|---|---|
| Maximizar chance de 14 | P(14) | Prêmio de 14 muito maior que o de 13 |
| Maximizar chance de 13 ou 14 | P(≥13), E[#13] | Pote de 14 baixo ou muito dividido |
| Retorno esperado | EV (abaixo) | Sempre exige prêmio provável e rateio |

```
EV = P(14) · E[ Pote14 / (1 + N14_outros) ]  +  E[#apostas 13] · E[ Prêmio13 ]  −  custo
```

Premissas necessárias para afirmar EV positivo, **nenhuma disponível hoje**: Pote14 do concurso (a Caixa publica a estimativa; não achei a do 1275), distribuição de N14_outros e N13_outros, e P(14) real.

Dois cuidados que os dados observados já mostram:

- **Seleção adversa:** quando os favoritos vencem, há muitas apostas com 13 acertos e o prêmio por aposta cai (R$ 1.809 no 1262 com 53 apostas; R$ 2.132 no 1268 com 47) contra R$ 13 mil a R$ 25 mil quando foram 3 a 5 apostas (1263, 1261, 1250). Uma estrutura voltada a favoritos acerta justamente nos cenários de prêmio dividido.
- **Reconciliação:** o prêmio de 14 do 1262 (3 × R$ 332.322,97) não bate com 70% da arrecadação inferida pelo pote de 13 mais o acumulado de R$ 527.150,63 do 1261. Alguma das cifras extraídas está errada; conferir na Caixa.

Checagem de ordem de grandeza (não é EV): com P(14) do modelo, A precisa de prêmio de 14 de ~R$ 90 mil por ganhador só para empatar, sem contar 13 acertos e rateio; com prêmio de 13 de R$ 2.000 por aposta, ~R$ 56 mil. Com corte de 1/3 em P(14), cerca de R$ 270 mil. Prêmios de 14 acertos já foram de R$ 332 mil (1262), com acumulados na casa de milhões em outros concursos, mas esses valores dependem de rateio e acumulado que não conheço para o 1275.

## 7. Registro e avaliação contínua

Registrar por concurso e por jogo (uma linha por jogo, uma tabela por concurso):

- Concurso, data/hora da coleta, jogo, mandante e visitante.
- Odds 1/X/2 por casa e a média, com horário. Probabilidades Shin, proporcional e potência. Prognósticos das fontes (nome, link, data).
- Notícias que alteraram a estimativa: fonte, link, data/hora, jogador/jogo, ajuste em p.p., motivo.
- Estimativa final, volante (cobertura por jogo), estrutura e custo.
- Resultado real (1/X/2 e placar), acertos no volante.
- Arrecadação, ganhadores de 14 e 13, prêmios, estimativa e acumulado.

Avaliação:

- Só testar com informação disponível **antes** do jogo (odds e notícias com carimbo de data/hora anterior ao início). Nada de reconstruir odds depois do resultado.
- Métricas por jogo: log loss e escore de Brier; calibração por faixa de probabilidade; frequência de empates contra o previsto.
- Comparar sempre com: (1) mercado Shin sem ajustes, (2) taxas-base 45/26/29, (3) "sempre o favorito".
- Mínimo de 30 concursos (420 jogos) antes de qualquer conclusão: nessa amostra o erro-padrão de uma taxa de empate de ~26% é ~2,1 p.p., contra 5,9 p.p. com 56 jogos.
- Só declarar vantagem sobre o mercado se o intervalo de confiança da diferença de log loss excluir zero. Um prêmio de 13 ou 14 isolado não conta como evidência.

## 8. Dados adicionais necessários

1. **Histórico de odds por concurso** (abertura e fechamento, por casa), para medir calibração e viés de empate.
2. **Resultados históricos dos concursos** (já disponíveis em matérias; precisam ser compilados) e **dados oficiais da Caixa** por concurso: arrecadação, ganhadores e prêmios de 14/13, rolagens.
3. **Distribuição de apostas da multidão**: a enquete da Vovoteca (perto de mil votos) é um proxy de popularidade das escolhas e serve para estimar rateio.
4. **Fonte independente de força das equipes**: Elo ou equivalente para clubes brasileiros e europeus (a fonte que tentei bloqueou acesso automatizado), xG, gols, forma recente, mandante/visitante.
5. **Escalações oficiais** (1 a 3 horas antes) e relatórios médicos com data e hora.
6. **Confirmação do prazo e do preço** no app da Caixa (prazo de sábado e R$ 2,00 por combinação).

## 9. Limitações desta versão

- Sem estimativa independente (item 4 da seção 4).
- Sem palpites de fontes independentes para o 1275.
- Resultados e prêmios passados vêm de matérias de imprensa lidas por ferramenta de extração, com ao menos uma inconsistência (concurso 1262). Não substituem os dados oficiais da Caixa.
- Retorno financeiro não calculado: faltam estimativa de prêmio, rateio e probabilidade real.
