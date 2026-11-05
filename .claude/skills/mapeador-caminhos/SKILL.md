---
name: mapeador-caminhos
description: Roteiro do João para analisar cada jogo da Loteca (tronco, galhos, raízes, fruto). Usar ao montar ou revisar a análise de um concurso, ao preencher as fichas do volante e antes de decidir duplos e triplos.
---

# Mapeador de Caminhos Invisíveis (Loteca)

Ideia do João Marcos (05/11/2026), adaptada às regras do projeto (CLAUDE.md). Roteiro de **raciocínio**: ajuda a não esquecer nada. **Não** substitui as probabilidades do mercado nem os critérios de zebra.

Para cada um dos 14 jogos, nesta ordem:

## 🌳 Passo 1: Tronco (o favorito da massa), com dado medido
- Onde a multidão está de fato: `MULTIDAO` em `scripts/loteca_<N>.py` (VovoEnquete + Guia da Loteria, média ponderada pelos votos).
- Comparar com o mercado (`FONTES`, média). Registrar:
  - **multidão > mercado em ≥ 10 p.p.** no favorito: o público exagera;
  - **👥↓ pouco apostado**: resultado que a multidão marca ≥ 10 p.p. abaixo do mercado.
- ❌ Não supor para onde a massa vai ("peso da camisa", "mandante"): **medir**. Sem enquete, escrever "multidão não medida".

## 🌿 Passo 2: Galhos (três cenários). Pesos = mercado, nunca fixos
Os pesos são as probabilidades do mercado (média das fontes, sem margem). Para cada cenário, **investigar** e registrar fato com fonte e data:
- **A. O favorito confirma:** o que sustenta o preço (forma, elenco, mando).
- **B. Desgaste oculto:** jogou no meio da semana? Viagem longa? Rodízio anunciado? Desfalque por fadiga ou cartão? → tag `rotacao`, bloco "Elenco" da ficha.
- **C. Necessidade desesperada:** rebaixamento, acesso, mata-mata (ida ou volta e placar da ida), foco em outra competição? → bloco "Contexto"; tags `mata-mata`, `serieB-reta-final`.
- **Os pesos só mudam** por notícia **confirmada e posterior à coleta de odds**, registrada em `AJ` com fonte, data, p.p. e motivo. Notícia anterior às odds **já está no preço**: não ajustar.

## 🪱 Passo 3: Raízes (fatores que a tabela não mostra)
Registrar na ficha e como **tag** para o banco medir. **Não ajustam probabilidade** até haver evidência no histórico:
- **Clima e gramado:** previsão com fonte e horário (Open-Meteo, MET Norway, INMET). Chuva forte e gramado pesado → tag `chuva`.
- **Tabu e rivalidade:** `scripts/tabela.py --times LIGA:CASA:FORA` e FootyStats. Teste de 05/11 (4.192 jogos): tabu **já está no preço** do mercado.
- **Arbitragem e pressão:** árbitro escalado, média de cartões, estádio lotado ou vazio → tag `arbitro`/`pressao`.
- **"Coisas bobas":** o que o João escrever em "Sua leitura" é lido antes de fechar o cartão.

## 🍎 Passo 4: Fruto (duplos e triplos cirúrgicos)
1. `python3 scripts/fronteira.py <N>`: todas as estruturas até o teto (R$ 600), **sem estruturas dominadas**.
2. Escolher a estrutura **junto com o João**, perto do fechamento.
3. **Par do duplo:** os 2 resultados mais prováveis; em **par-moeda** (2º e 3º a < 2 p.p.), cobrir o resultado **menos apostado pela multidão** (mesma chance, menos gente para dividir).
4. **Triplo natural:** jogos de três vias (nenhum resultado acima de ~40%) e mata-mata de volta com placar aberto.
5. Conferir P(14), P(≥13) e E[#13]. Sem 14 no concurso, o prêmio vai para os 13 (acontece em ~45–50% dos concursos).

## Saída
- Atualizar as fichas do volante (blocos: elenco, contexto, clima, H2H, notícias, multidão, analistas).
- Registrar tags e AJ em `scripts/loteca_<N>.py` e rodar `--registrar`.
- Separar sempre **fato confirmado**, **estimativa estatística** e **opinião**.
