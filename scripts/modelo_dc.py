"""
Modelo independente do mercado: Dixon-Coles com decaimento temporal.

Para que serve: SEGUNDA OPINIÃO. Não entra no cartão. Sinaliza jogos em que o
mercado e um modelo de gols divergem ≥ 3 p.p. — que só conta como critério de
zebra se o backtest mostrar que essa divergência acerta mais que o mercado.

Modelo (Dixon & Coles, 1997):
  gols_mandante ~ Poisson(ataque_casa * defesa_fora * mando)
  gols_visitante ~ Poisson(ataque_fora * defesa_casa)
  + correção ρ nos placares 0x0, 1x0, 0x1, 1x1 (o Poisson puro erra empates baixos)
  + peso exp(-ξ·dias) para jogos antigos.
Ajuste: máxima verossimilhança ponderada por iteração (estilo Maher) para as
forças, e busca em grade para ρ. Só numpy.

Ideia trazida da avaliação de repositórios (MacTahminBotu / ProphitBet);
código próprio. Dados: football-data.co.uk (scripts/dados_fd.py).

Uso:
  python3 scripts/modelo_dc.py --backtest          # mede contra o mercado de fechamento
  python3 scripts/modelo_dc.py --prever E0 "Man United" "Aston Villa"
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import glob
import math
import os
import sys
from collections import defaultdict

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(RAIZ, "dados", "fd")
XI = 0.0018      # decaimento por dia (meia-vida ~1 ano). Ajustar só em validação cronológica.
MAXG = 10        # placar máximo na matriz


def _data(s):
    for fmt in ("%d/%m/%Y", "%d/%m/%y"):
        try:
            return dt.datetime.strptime(s, fmt).date()
        except ValueError:
            pass
    return None


def _odd(x):
    try:
        v = float(x)
        return v if v > 1 else None
    except (TypeError, ValueError):
        return None


TEMPORADA = {}  # (liga, data, casa, fora) -> temporada (coluna Season do BRA.csv ou prefixo do arquivo, ex.: "2526")


def carregar(liga):
    """Lista de jogos (data, casa, fora, gc, gf, odds_fech|None) de uma liga.
    Preenche TEMPORADA com a temporada oficial de cada jogo."""
    js = []
    arqs = [os.path.join(DIR, "BRA.csv")] if liga == "BRA" else sorted(glob.glob(os.path.join(DIR, f"*_{liga}.csv")))
    for arq in arqs:
        with open(arq, newline="", encoding="utf-8-sig", errors="ignore") as fh:
            for r in csv.DictReader(fh):
                h, a = (r.get("HomeTeam") or r.get("Home")), (r.get("AwayTeam") or r.get("Away"))
                gh, ga = (r.get("FTHG") or r.get("HG")), (r.get("FTAG") or r.get("AG"))
                d = _data(r.get("Date", ""))
                if not (h and a and d) or gh in (None, "") or ga in (None, ""):
                    continue
                o = [_odd(r.get("AvgCH")), _odd(r.get("AvgCD")), _odd(r.get("AvgCA"))]
                js.append((d, h, a, int(float(gh)), int(float(ga)), None if None in o else o))
                TEMPORADA[(liga, d, h, a)] = (r.get("Season") or "").strip() if liga == "BRA" else os.path.basename(arq).split("_")[0]
    js.sort(key=lambda x: x[0])
    return js


def _tau(x, y, lh, la, rho):
    if x == 0 and y == 0:
        return 1 - lh * la * rho
    if x == 0 and y == 1:
        return 1 + lh * rho
    if x == 1 and y == 0:
        return 1 + la * rho
    if x == 1 and y == 1:
        return 1 - rho
    return 1.0


def ajustar(jogos, ate, xi=XI, it=60):
    """Ajusta forças com jogos anteriores a `ate`. Devolve dict com parâmetros."""
    js = [j for j in jogos if j[0] < ate]
    if len(js) < 60:
        return None
    times = sorted({j[1] for j in js} | {j[2] for j in js})
    ix = {t: i for i, t in enumerate(times)}
    n = len(times)
    H = np.array([ix[j[1]] for j in js]); A = np.array([ix[j[2]] for j in js])
    GH = np.array([j[3] for j in js], float); GA = np.array([j[4] for j in js], float)
    W = np.exp(-xi * np.array([(ate - j[0]).days for j in js], float))
    att = np.ones(n); dfn = np.ones(n); home = 1.3
    for _ in range(it):
        # ataque: gols marcados / gols esperados com ataque=1
        num = np.bincount(H, W * GH, n) + np.bincount(A, W * GA, n)
        den = np.bincount(H, W * dfn[A] * home, n) + np.bincount(A, W * dfn[H], n)
        att = num / np.maximum(den, 1e-9)
        att /= att.mean()
        num = np.bincount(A, W * GH, n) + np.bincount(H, W * GA, n)
        den = np.bincount(A, W * att[H] * home, n) + np.bincount(H, W * att[A], n)
        dfn = num / np.maximum(den, 1e-9)
        home = (W * GH).sum() / max((W * att[H] * dfn[A]).sum(), 1e-9)
    lh = att[H] * dfn[A] * home
    la = att[A] * dfn[H]
    melhor, rho = -1e18, 0.0
    for r in np.linspace(-0.2, 0.1, 31):
        ll = 0.0
        for x, y, a, b, w in zip(GH, GA, lh, la, W):
            if x <= 1 and y <= 1:
                t = _tau(int(x), int(y), a, b, r)
                ll += w * math.log(max(t, 1e-9))
        if ll > melhor:
            melhor, rho = ll, r
    return {"att": dict(zip(times, att)), "def": dict(zip(times, dfn)), "home": home, "rho": rho}


def prever(par, casa, fora):
    """P(1), P(X), P(2) do Dixon-Coles; None se algum time não estiver no ajuste."""
    if not par or casa not in par["att"] or fora not in par["att"]:
        return None
    lh = par["att"][casa] * par["def"][fora] * par["home"]
    la = par["att"][fora] * par["def"][casa]
    g = np.arange(MAXG + 1)
    ph = np.exp(-lh) * lh ** g / np.array([math.factorial(int(k)) for k in g])
    pa = np.exp(-la) * la ** g / np.array([math.factorial(int(k)) for k in g])
    mat = np.outer(ph, pa)
    for x in (0, 1):
        for y in (0, 1):
            mat[x, y] *= _tau(x, y, lh, la, par["rho"])
    mat /= mat.sum()
    return [float(np.tril(mat, -1).sum()), float(np.trace(mat)), float(np.triu(mat, 1).sum())]


def rps(p, k):
    """Ranked probability score (ordinal 1 < X < 2); menor = melhor."""
    o = [1.0 if i == k else 0.0 for i in range(3)]
    c1, c2 = p[0] - o[0], p[0] + p[1] - o[0] - o[1]
    return (c1 * c1 + c2 * c2) / 2


def backtest(ligas, desde):
    print(f"Backtest rodada a rodada (ajuste semanal só com jogos anteriores) desde {desde}")
    print("Referência: odds médias de FECHAMENTO, margem removida por Shin.\n")
    tot = defaultdict(float)
    div = defaultdict(float)
    for liga in ligas:
        js = carregar(liga)
        teste = [j for j in js if j[0] >= desde and j[5]]
        if not teste:
            continue
        par, semana = None, None
        s = defaultdict(float)
        for d, h, a, gh, ga, o in teste:
            w = d - dt.timedelta(days=d.weekday())
            if w != semana:
                par, semana = ajustar(js, w), w
            pdc = prever(par, h, a)
            if pdc is None:
                continue
            pm = m.shin(o)
            k = 0 if gh > ga else (1 if gh == ga else 2)
            s["n"] += 1
            s["ll_dc"] += -math.log(max(pdc[k], 1e-9)); s["ll_mk"] += -math.log(pm[k])
            s["rps_dc"] += rps(pdc, k); s["rps_mk"] += rps(pm, k)
            s["px_dc"] += pdc[1]; s["x"] += k == 1
            # jogos com divergência ≥ 3 p.p. em algum resultado
            if max(abs(pdc[i] - pm[i]) for i in range(3)) >= 0.03:
                div["n"] += 1
                div["ll_dc"] += -math.log(max(pdc[k], 1e-9)); div["ll_mk"] += -math.log(pm[k])
        if s["n"]:
            n = s["n"]
            print(f"  {liga:<4} n={int(n):>4} | log loss DC {s['ll_dc'] / n:.4f} x mercado {s['ll_mk'] / n:.4f} "
                  f"| RPS DC {s['rps_dc'] / n:.4f} x {s['rps_mk'] / n:.4f} | P(X) DC {100 * s['px_dc'] / n:4.1f}% x real {100 * s['x'] / n:4.1f}%")
            for k_, v in s.items():
                tot[k_] += v
    if tot["n"]:
        n = tot["n"]
        sk = 1 - tot["ll_dc"] / tot["ll_mk"]
        print(f"\n  TOTAL n={int(n)} | log loss DC {tot['ll_dc'] / n:.4f} x mercado {tot['ll_mk'] / n:.4f} | skill vs mercado {100 * sk:+.2f}%")
    if div["n"]:
        n = div["n"]
        print(f"  Só jogos com divergência ≥ 3 p.p.: n={int(n)} | log loss DC {div['ll_dc'] / n:.4f} x mercado {div['ll_mk'] / n:.4f}")
        print("  (se o mercado ganhar aqui também, a divergência do DC NÃO serve como critério de zebra)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--backtest", action="store_true")
    ap.add_argument("--desde", default="2025-08-01")
    ap.add_argument("--ligas", nargs="*", default=["E0", "SP1", "I1", "F1", "D1", "E1", "BRA"])
    ap.add_argument("--prever", nargs=3, metavar=("LIGA", "CASA", "FORA"))
    a = ap.parse_args()
    if a.backtest:
        backtest(a.ligas, dt.date.fromisoformat(a.desde))
    if a.prever:
        liga, casa, fora = a.prever
        par = ajustar(carregar(liga), dt.date.today() + dt.timedelta(days=1))
        p = prever(par, casa, fora)
        print(f"{casa} x {fora}: " + ("times não encontrados" if p is None else " / ".join(f"{100 * x:.1f}%" for x in p)))


if __name__ == "__main__":
    main()
