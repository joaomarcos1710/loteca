"""
Banco de dados da Loteca: registra previsões, resultados e cartões, e mede
o que funciona ao longo dos concursos.

Arquivos (CSV, abrem no Excel/Google Sheets):
  dados/jogos.csv   — 1 linha por jogo: odds, probabilidades (mercado e modelo),
                      ajustes, tags, termômetro da multidão, resultado.
  dados/cartoes.csv — 1 linha por cartão apostado: estrutura, custo, P(14),
                      P(>=13), E[#13], acertos e prêmio.

Perguntas que o banco responde (python3 scripts/banco.py):
  1. O modelo ajustado bate o mercado puro? (log loss / Brier acumulados)
  2. As probabilidades estão calibradas? (favoritos de 60% vencem ~60%?)
  3. Quais tags enganam o mercado? (rotação, copa, clássico, par-moeda...)
  4. "Zebra com evidência" acerta mais do que o mercado previa?
  5. Os cartões fazem os acertos esperados? (esperado x realizado)

Regra: nenhuma conclusão antes de 30 concursos. Diferenças pequenas são ruído.
"""

from __future__ import annotations

import csv
import math
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DADOS = os.path.join(RAIZ, "dados")
ARQ_JOGOS = os.path.join(DADOS, "jogos.csv")
ARQ_CARTOES = os.path.join(DADOS, "cartoes.csv")

COLS_JOGOS = [
    "concurso", "jogo", "data", "competicao", "mandante", "visitante",
    "odd1", "oddX", "odd2", "fonte_odds", "hora_odds",
    "mkt1", "mktX", "mkt2",            # Shin puro (mercado sem margem)
    "mod1", "modX", "mod2",            # cenário base (Shin + AJ)
    "aj", "motivo_aj",
    "tags",                            # separadas por ';' (ex.: rotacao;copa;classico)
    "zebra_evidencia",                 # resultado apontado como zebra com evidência ('' se nenhum)
    "par_moeda",                       # 1 se 2º e 3º a < 2 p.p.
    "multidao1", "multidaoX", "multidao2",  # % de menções no termômetro (se houver)
    "placar", "resultado",             # resultado: 1 / X / 2 (90 minutos)
]
COLS_CARTOES = [
    "concurso", "cartao", "estrategia", "coberturas", "combinacoes", "custo",
    "p14", "p_ge13", "e13", "acertos", "premio", "observacao",
]


def _ler(arq):
    if not os.path.exists(arq):
        return []
    with open(arq, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _gravar(arq, cols, linhas):
    os.makedirs(DADOS, exist_ok=True)
    with open(arq, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for ln in linhas:
            w.writerow({c: ln.get(c, "") for c in cols})


def _f(x):
    return f"{x:.4f}"


# ---------------------------------------------------------------------------
# Registro
# ---------------------------------------------------------------------------

def registrar_previsoes(concurso, jogos, odds, cens, aj=None, motivos_aj=None, info=None):
    """
    Grava (ou substitui) as previsões de um concurso ANTES dos jogos.
    jogos: lista de "Mandante x Visitante"; info: {jogo_n: {data, competicao,
    fonte_odds, hora_odds, tags, zebra_evidencia, multidao1/X/2}}.
    """
    aj, motivos_aj, info = aj or {}, motivos_aj or {}, info or {}
    antigas = [ln for ln in _ler(ARQ_JOGOS) if ln["concurso"] != str(concurso)]
    resultados_antigos = {(ln["concurso"], ln["jogo"]): ln for ln in _ler(ARQ_JOGOS)}
    novas = []
    for i, (j, o) in enumerate(zip(jogos, odds), 1):
        mand, vis = [s.strip() for s in j.split(" x ", 1)]
        mk = cens["Shin puro"][i - 1]
        md = cens["base (Shin+AJ)"][i - 1]
        ln = {
            "concurso": concurso, "jogo": i, "mandante": mand, "visitante": vis,
            "odd1": o[0], "oddX": o[1], "odd2": o[2],
            "mkt1": _f(mk[0]), "mktX": _f(mk[1]), "mkt2": _f(mk[2]),
            "mod1": _f(md[0]), "modX": _f(md[1]), "mod2": _f(md[2]),
            "aj": ";".join(str(x) for x in aj[i]) if aj.get(i) else "",
            "motivo_aj": motivos_aj.get(i, ""),
            "par_moeda": int(m.par_moeda(md)),
        }
        ln.update(info.get(i, {}))
        velho = resultados_antigos.get((str(concurso), str(i)))
        if velho:  # preserva resultado se já lançado
            ln["placar"], ln["resultado"] = velho.get("placar", ""), velho.get("resultado", "")
        novas.append(ln)
    _gravar(ARQ_JOGOS, COLS_JOGOS, antigas + novas)


def registrar_resultados(concurso, placares):
    """placares: {jogo_n: 'gols_mandante-gols_visitante'} (90 minutos)."""
    linhas = _ler(ARQ_JOGOS)
    for ln in linhas:
        if ln["concurso"] == str(concurso) and int(ln["jogo"]) in placares:
            pl = placares[int(ln["jogo"])]
            a, b = (int(x) for x in pl.split("-"))
            ln["placar"] = pl
            ln["resultado"] = "1" if a > b else ("2" if b > a else "X")
    _gravar(ARQ_JOGOS, COLS_JOGOS, linhas)


def registrar_cartao(concurso, cartao, estrategia, coberturas, metricas=None,
                     acertos="", premio="", observacao=""):
    """coberturas: lista de 14 strings ('1', 'X2', '1X2'...)."""
    linhas = [ln for ln in _ler(ARQ_CARTOES)
              if not (ln["concurso"] == str(concurso) and ln["cartao"] == cartao)]
    comb = math.prod(len(c) for c in coberturas)
    mt = metricas or {}
    linhas.append({
        "concurso": concurso, "cartao": cartao, "estrategia": estrategia,
        "coberturas": " ".join(coberturas), "combinacoes": comb, "custo": f"{comb * m.PRECO:.2f}",
        "p14": _f(mt["P14"]) if mt else "", "p_ge13": _f(mt["P>=13"]) if mt else "",
        "e13": _f(mt["E13"]) if mt else "", "acertos": acertos, "premio": premio,
        "observacao": observacao,
    })
    _gravar(ARQ_CARTOES, COLS_CARTOES, linhas)


# ---------------------------------------------------------------------------
# Avaliação
# ---------------------------------------------------------------------------

def _p(ln, pref):
    return [float(ln[pref + k]) for k in ("1", "X", "2")]


def avaliar():
    jogos = [ln for ln in _ler(ARQ_JOGOS) if ln.get("resultado") in m.RES]
    if not jogos:
        print("Nenhum jogo com resultado lançado ainda.")
        return
    concursos = sorted({ln["concurso"] for ln in jogos}, key=int)
    print(f"Concursos avaliados: {len(concursos)} ({', '.join(concursos)}) | jogos: {len(jogos)}")
    if len(concursos) < 30:
        print(f"⚠️  Amostra pequena: {len(concursos)}/30 concursos. Tudo abaixo é indicativo, não conclusão.\n")

    # 1. Modelos
    res = [ln["resultado"] for ln in jogos]
    modelos = {
        "mercado (Shin puro)": [_p(ln, "mkt") for ln in jogos],
        "modelo (Shin+AJ)": [_p(ln, "mod") for ln in jogos],
        "taxas-base 45/26/29": [list(m.TAXAS_BASE)] * len(jogos),
    }
    print("1) Qualidade das probabilidades (menor = melhor)")
    for nome, ps in modelos.items():
        print(f"   {nome:<22} log loss {m.log_loss(ps, res):.3f} | Brier {m.brier(ps, res):.3f}")
    fav_ok = sum(1 for ln in jogos if m.RES[m.ordem(_p(ln, 'mkt'))[0]] == ln["resultado"])
    fav_esp = sum(max(_p(ln, "mkt")) for ln in jogos)
    print(f"   'sempre o favorito'    acertou {fav_ok}/{len(jogos)} (mercado esperava {fav_esp:.1f})")

    # 2. Calibração por faixa de probabilidade do favorito
    print("\n2) Calibração (favorito do mercado)")
    faixas = defaultdict(lambda: [0, 0, 0.0])
    for ln in jogos:
        p = _p(ln, "mkt")
        k = m.ordem(p)[0]
        b = min(int(p[k] * 10), 9) * 10
        faixas[b][0] += 1
        faixas[b][1] += m.RES[k] == ln["resultado"]
        faixas[b][2] += p[k]
    for b in sorted(faixas):
        n, ok, s = faixas[b]
        print(f"   {b}-{b + 10}%: n={n:>3} | venceu {100 * ok / n:5.1f}% | previsto {100 * s / n:5.1f}%")
    emp = sum(ln["resultado"] == "X" for ln in jogos)
    emp_esp = sum(float(ln["mktX"]) for ln in jogos)
    print(f"   Empates: {emp} observados x {emp_esp:.1f} previstos pelo mercado")

    # 3. Tags: o favorito falha mais do que o mercado previa?
    print("\n3) Por tag: favorito do mercado — realizado x previsto")
    por_tag = defaultdict(lambda: [0, 0, 0.0])
    for ln in jogos:
        p = _p(ln, "mkt")
        k = m.ordem(p)[0]
        tags = [t for t in (ln.get("tags") or "").split(";") if t]
        if ln.get("par_moeda") == "1":
            tags.append("par-moeda")
        for t in tags:
            por_tag[t][0] += 1
            por_tag[t][1] += m.RES[k] == ln["resultado"]
            por_tag[t][2] += p[k]
    if not por_tag:
        print("   (nenhuma tag registrada)")
    for t, (n, ok, s) in sorted(por_tag.items(), key=lambda x: -x[1][0]):
        print(f"   {t:<16} n={n:>3} | favorito venceu {ok} | mercado esperava {s:.1f}")

    # 4. Zebras com evidência
    zs = [ln for ln in jogos if ln.get("zebra_evidencia") in m.RES]
    print("\n4) Zebras com evidência")
    if zs:
        ok = sum(ln["zebra_evidencia"] == ln["resultado"] for ln in zs)
        esp = sum(float(ln["mkt" + ln["zebra_evidencia"]]) for ln in zs)
        espm = sum(float(ln["mod" + ln["zebra_evidencia"]]) for ln in zs)
        print(f"   n={len(zs)} | aconteceram {ok} | mercado esperava {esp:.1f} | modelo esperava {espm:.1f}")
    else:
        print("   (nenhuma registrada)")

    # 5. Cartões
    cartoes = [c for c in _ler(ARQ_CARTOES) if c.get("acertos")]
    print("\n5) Cartões: esperado x realizado")
    idx = defaultdict(dict)
    for ln in jogos:
        idx[ln["concurso"]][int(ln["jogo"])] = ln
    tot = defaultdict(lambda: [0, 0.0, 0, 0.0, 0.0, 0.0])
    for c in cartoes:
        covs = c["coberturas"].split()
        js = idx.get(c["concurso"], {})
        esp_ac = sum(sum(float(js[i]["mod" + r]) for r in cv) for i, cv in enumerate(covs, 1) if i in js)
        ac = int(c["acertos"])
        print(f"   {c['concurso']} {c['cartao']:<10} {c['estrategia']:<3} acertos {ac:>2} | esperado {esp_ac:4.1f}"
              f" | P14 {100 * float(c['p14'] or 0):.2f}% | custo R$ {c['custo']} | prêmio {c['premio'] or '0'}")
        t = tot[c["estrategia"]]
        t[0] += 1; t[1] += float(c["p14"] or 0); t[2] += ac == 14
        t[3] += float(c["custo"]); t[4] += float(c["premio"] or 0); t[5] += float(c["p_ge13"] or 0)
    for e, (n, p14, h14, custo, premio, pge13) in tot.items():
        print(f"   Estratégia {e}: {n} cartões | 14 esperados {p14:.3f}, obtidos {h14} | "
              f">=13 esperados {pge13:.2f} | gasto R$ {custo:.2f} | prêmios R$ {premio:.2f}")


if __name__ == "__main__":
    avaliar()
