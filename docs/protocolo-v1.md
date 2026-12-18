# Protocolo de avaliação: versão 1

> **Aprovado pelo João em 17/11/2026. Vale a partir do concurso 1284.** Escrito depois da revisão de sete IAs (`docs/resposta-as-ias.md`). Só muda em revisão programada, e a mudança abre a versão 2. Resultados de versões diferentes não se somam.

## 1. Hipótese nula
O método **não tem vantagem** sobre o consenso de mercado. O projeto existe para tentar refutar isso, e não para colecionar sinais.

## 2. Três perguntas, três métricas
| Pergunta | Métrica principal | Comparação |
|---|---|---|
| As probabilidades são boas? | Log loss por jogo, diferença pareada | Mercado puro, sem ajuste |
| Sabemos prever o rateio? | Erro em log do número de apostas com 14 (previsto antes × real) | Conta por independência com a enquete |
| O cartão foi bem escolhido? | P(14) previsto e custo; prêmio − custo só como registro | Cartão "todos os favoritos" no mesmo custo |

Acertos, Brier e o placar da disputa continuam no volante, mas são secundários.

## 3. Registro antes dos jogos (hora de corte)
- **Hora de corte:** o fechamento das apostas do concurso. Nada coletado depois entra na previsão.
- Gravado antes do corte: probabilidades por fonte (com hora, e spread e volume quando houver), consenso, enquete, ajustes com motivo e fonte, previsão de ganhadores, cartões e sinais marcados, **inclusive os que não foram usados**.
- Regra de liquidação de cada mercado conferida: vale o resultado de 90 minutos mais acréscimos.

## 4. Limites congelados na versão 1
Zebra 0–12%; público inflado: multidão > mercado + 10 p.p.; valor escondido: mercado ≥ 15% e (razão ≥ 1,25 ou diferença ≥ 8 p.p.); dispersão ≥ 3 p.p.; par-moeda < 2 p.p. São **hipóteses em teste**, e não regras validadas. "Público inflado" e "valor escondido" contam como um sinal só.

## 5. Como testar
- Diferença pareada de log loss, com reamostragem (bootstrap) **por concurso**.
- Tamanho de amostra: recalcular com `python3 scripts/poder_amostra.py`. Medido em 17/11/2026: a diferença entre fontes boas é de 0,03% a 0,24% de log loss; detectar 0,2% pede cerca de 700 concursos. **30 concursos só detectam efeito grande ou erro grosseiro.**
- Revisão a cada 10 concursos: só leitura dos números. Aos 30: primeira avaliação formal, sem direito a declarar vantagem.

## 6. Decisões do João (17/11/2026)
| Tema | Decisão |
|---|---|
| Teto por mês ou ano | **Não criar.** Continua só o teto de R$ 600 por concurso, que é **limite, e não meta**: o João apostou abaixo dele em todos os concursos e pode descer até 4 duplos (R$ 32) quando achar a aposta desnecessária. O volante mostra o gasto acumulado e a perda esperada. |
| Regra de parada | **O Claude avisa** quando entender que não vale continuar. Critérios do aviso logo abaixo. |
| Painel de agentes | **Números desligados.** Fica só a coleta de notícias e escalações. Os registros antigos ficam em `dados/painel.csv`. |
| Bolsa do Vovoteca | **Dentro da média** de probabilidade. Registrado: ela usa o mesmo mercado das outras fontes, então dá peso extra a esse mercado. |
| Ajuste por notícia | **Zero no cartão.** O ajuste é anotado em sombra (jogo, p.p., motivo, fonte, hora) e auditado contra a cotação na hora do jogo. Se a auditoria mostrar que ele acerta a direção, volta na revisão. |

**Notícias continuam centrais** (pedido do João): elas definem a hora de coletar as cotações (sempre depois da notícia), decidem o par do duplo quando dois resultados estão a menos de 2 p.p. e marcam os jogos de alta incerteza.

**Quando o Claude avisa que não vale continuar:**
- em toda revisão de 10 concursos, mostra gasto, prêmios, perda esperada e se algum sinal ou modelo bateu a referência;
- avisa de forma explícita se, aos 30 concursos, a previsão do número de ganhadores não for melhor que a conta simples;
- avisa na hora se a aposta subir depois de uma perda, ou se o gasto passar a pesar no orçamento do João;
- registro permanente: pelo valor esperado, a aposta nunca "vale" (devolve cerca de R$ 0,39 por real). O que se compra é diversão e chance de prêmio. A parte de pesquisa não depende do tamanho da aposta.

## 7. Estudo do rateio (bloco B): desenho combinado em 17/11/2026
Não mexe em probabilidades, estruturas nem cartões. Só mede.
- **Modelos comparados:** M0 = escolhas independentes; M1 = independentes, com preferência extra pelo consenso (um expoente); M2 = mistura de apostadores independentes com uma fração λ de apostadores "de consenso", que agem sobre o cartão inteiro.
- **Alvo:** número de apostas com 14 por concurso (Poisson; binomial negativa como alternativa). Segunda medida: a razão entre ganhadores de 13 e de 14.
- **Dados:** histórico da Caixa. **Primeiro passo:** medir em quantos concursos antigos há cotação para os 14 jogos; sem isso o estudo não é viável.
- **Validação:** só no tempo (ajusta no passado, testa no futuro). O resultado é registrado mesmo que nenhum modelo melhore nada.
- **Limite conhecido:** sem as escolhas da multidão na época, o parâmetro é uma calibração reduzida, e não uma descrição de como as pessoas apostam.
- **Unidades:** todo efeito mínimo detectável é escrito em log loss absoluto (por exemplo, 0,002), além do percentual.
