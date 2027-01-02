# Loteca

Análise semanal da **Loteca** (Caixa): relatórios pré-concurso, cartões apostados, apurações, radares de notícias, metodologia e o modelo de probabilidades em Python.

> Nada aqui é promessa de ganho. As probabilidades são estimativas com premissas declaradas (jogos independentes, mercado sem margem) e ainda **sem validação histórica suficiente** (meta: 30 concursos).

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `relatorios/` | Relatório pré-concurso (formato A–H) |
| `cartoes/` | Cartões efetivamente apostados |
| `apuracoes/` | Resultados, comparação entre cartões, calibração, aprendizados |
| `radares/` | Notícias e adendos entre o relatório e o prazo |
| `metodologia/` | Estudos (`estudos-2026-11-05.md`); protocolo em `docs/protocolo-v1.md` |
| `scripts/` | Modelo: remoção de margem (Shin, proporcional, potência), cenários, otimizador de duplos/triplos |
| `volante/` | Volante interativo em HTML |

## Rodar o modelo

```bash
python3 scripts/loteca_1280.py
```

Para um novo concurso: copie o script do último concurso para `loteca_<N>.py`, troque `N` (nomes), `ODDS` e `AJ` (ajustes por notícia) e rode.

## Histórico

| Concurso | Estrutura apostada | Acertos |
|---|---|---|
| 1275 | — | 9 |
| 1277 | 6 duplos (R$ 128) | 7 |
| 1278 | 4 triplos (R$ 162) | sem apuração |
| 1279 | 2 triplos + 4 duplos (R$ 288) | 8 |
| 1280 | 2 triplos + 4 duplos (R$ 288) | 12 |

Briefing completo para o Claude Code: [`CLAUDE.md`](CLAUDE.md).
