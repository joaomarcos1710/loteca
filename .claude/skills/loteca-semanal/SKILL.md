---
name: loteca-semanal
description: Rotina semanal da Loteca do João Marcos. Use quando ele pedir para montar, preparar ou atualizar um concurso da Loteca (relatório, volante, cartão, painel de agentes, apuração) ou disser "rodar a semana", "preparar o concurso N". Coleta dados, calcula probabilidades, roda um painel pequeno de agentes independentes em MODO SOMBRA, sugere estruturas e registra tudo para medir se o método tem vantagem.
---

# Loteca semanal

Leia primeiro o `CLAUDE.md` do repositório: ele manda. Esta skill só organiza a ordem do trabalho.

**Regras que valem em todos os passos**
- Responder em português do Brasil, direto, com número e fonte. Se não tiver certeza, dizer e pesquisar.
- Não prometer ganho. O valor esperado é negativo; P(14) maior não é lucro.
- Teto: R$ 600 por concurso. Nunca passar sem autorização expressa. A estrutura final é escolhida junto com o João, perto do fechamento.
- Não inventar odds, lesões, fontes ou palpites. Separar fato confirmado, estimativa e opinião.
- Não contornar sites que bloqueiam acesso automatizado.
- Contrato anti-tilt: não mudar o método por causa de um concurso. Revisão a cada 10 concursos.

## 1. Identificar o concurso
Grade, datas, horários e **prazo** (confirmar no app Loterias CAIXA; varia por concurso). Se o prazo for menos de 24 h à frente, avisar o João antes de seguir.

## 2. Coletar (com horário e fonte)
- Odds: `python3 scripts/kalshi.py AAAA-MM-DD` mais as outras fontes do CLAUDE.md. Cada fonte separada em `FONTES` do `scripts/loteca_<N>.py`.
- Enquete da multidão (VovoEnquete, Guia da Loteria). **Nunca votar** para destravar os percentuais.
- Notícias de desfalque, escalação e rotação (coleta, não método; desde 28/11/2026):
  - **Fonte principal: Exa** (`web_search_exa`, com `objective` pedindo matérias das últimas 48 h; `web_fetch_exa` para ler a página). Ele devolve data e hora de cada matéria. Fallback: WebSearch/Firecrawl, marcando "data/hora não confirmada" no registro.
  - Registrar por jogo: fato, jornal, **data e hora da matéria**, link. Descartar prévia sem data ou de outra data/rodada. Em conflito entre matérias, vale a **mais recente** e o conflito fica anotado como dúvida.
  - Dúvidas (relacionados, goleiro, suspensão) voltam a ser checadas na manhã do dia do jogo e na hora dos relacionados oficiais.
  - Só registrar indisponibilidade de jogador por fato confirmado por veículo reconhecido; boato sobre vida privada ou processo não entra, e quando entra (ex.: prisão confirmada por vários veículos) registrar apenas a indisponibilidade.
  - Isto **não altera probabilidade**: ajuste por notícia segue zero no cartão (protocolo v1) e só é anotado em sombra.
- Guardar retrato datado em `dados/odds/` e em `radares/`.

## 3. Modelo (código, não LLM)
Copiar o último `scripts/loteca_<N>.py`, atualizar `JOGOS`, `FONTES`, `ENQUETES`, `TAGS`, e rodar com `--registrar`. Probabilidade = média das fontes sem margem (Shin). Conferir a dispersão entre fontes (≥ 3 p.p. = sinal de notícia ou mercado fraco).

## 4. Painel de agentes — MODO SOMBRA
> ⚠️ **DESLIGADO em 17/11/2026** (decisão do João, protocolo versão 1): não rodar o painel numérico. Fazer só a coleta de notícias e escalações por jogo. Se houver vontade de ajustar uma probabilidade por notícia, anotar o ajuste em sombra (jogo, p.p., motivo, fonte, hora); ele **não entra no cartão**. O texto abaixo fica como registro.
Objetivo: medir se um painel pequeno bate o mercado. **O resultado do painel NÃO entra no cartão.** Agentes LLM não têm backtest honesto (o modelo pode "lembrar" resultados passados); só vale o teste para frente.

1. Escolher 5 lentes. Cada uma vira um subagente (ferramenta Agent), **rodando em paralelo e sem ver os outros**:
   - **Notícias e escalação:** desfalques, relacionados, rotação.
   - **Motivação e calendário:** rebaixamento, título, jogo morto, mata-mata, descanso.
   - **Contrário à multidão:** onde a enquete exagera no favorito (usa multidão × mercado).
   - **Cético:** ataca o modelo e procura erro nos dados (odd velha, fonte copiada).
   - **Estatístico:** série, tabu, confronto direto, ajuste de mando; desconfia de amostra pequena.
2. Cada agente recebe só: grade, probabilidades do modelo, enquete, notícias coletadas. Não recebe a opinião dos outros nem o palpite do João.
3. Cada agente devolve **somente JSON** neste formato (ajuste em p.p. para 1, X, 2; soma ~0; máximo ±7 por resultado; motivo e fonte obrigatórios quando o ajuste não é zero; jogo sem ajuste = concorda com o mercado):
   ```json
   {"agente": "noticias", "jogos": {"4": {"aj": [-2.0, 1.0, 1.0], "motivo": "...", "fonte": "...", "data": "05/11"}}}
   ```
4. Gravar cada um: `python3 scripts/painel.py registrar <N> agente.json` (recusa palpite depois dos resultados).
5. Ver a média em log-odds contra o mercado: `python3 scripts/painel.py agregar <N>`.
6. Mostrar ao João os jogos onde o painel mais diverge do mercado, como **informação**, nunca como decisão.

Zebra continua exigindo 2 de 4 sinais de evidência (CLAUDE.md). Voto de agente não conta como sinal.

## 5. Estrutura do cartão
`python3 scripts/fronteira.py <N>` e `python3 scripts/sugestoes.py <N>`. Mostrar P(14), P(≥13) e retorno estimado. Nunca recomendar estrutura dominada. A multidão real é desconhecida: o retorno é estimativa grosseira. Decidir **junto com o João**, perto do fechamento.

## 6. Registrar
- Cartões e probabilidades no banco do volante (artefato **Loteca Volante**, link no CLAUDE.md): documentos `concursos/<N>`, `jogos/<N>-<nn>`, `cartoes/<N>-<autor>`. Não criar artefato novo por concurso.
- `relatorios/loteca-<N>-relatorio.md` (formato A–H), `cartoes/loteca-<N>-cartao-apostado.md` depois da aposta.
- Commit por etapa, mensagem clara.

## 7. Depois dos jogos
- Resultados na aba **Ao vivo** do volante (os acertos saem sozinhos) e `banco.registrar_resultados`.
- `python3 scripts/banco.py` (modelo × mercado) e **`python3 scripts/painel.py avaliar`** (cada agente e a média × mercado, pareado, nos mesmos jogos).
- Escrever `apuracoes/loteca-<N>-apuracao.md` com aprendizados, sem mudar o método por um concurso.

## Quando o painel pode entrar no cartão
Só se, depois de **30 concursos apurados**, a média do painel tiver ganho de Brier positivo sobre o mercado com |t| > 2 e o ganho se mantiver em duas revisões seguidas (a cada 10 concursos). Antes disso o painel é só medição. Se não provar ganho, os agentes ficam desligados, como já aconteceu com o Professor e o Advogado em 06/11/2026.

## Armadilhas
- 2.000 agentes ≠ 2.000 opiniões: são o mesmo modelo com os mesmos dados. Poucos agentes, com lentes e dados diferentes.
- Agentes que conversam convergem para o consenso. Por isso as opiniões são formadas isoladas.
- Média de agentes tende ao favorito. Para P(14) isso ajuda; para o prêmio, não (divide com mais gente). A decisão do cartão usa o otimizador, não a votação.
