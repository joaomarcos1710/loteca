"""
Calibra os métodos de remoção de margem com milhares de jogos reais
(football-data.co.uk, odds médias de fechamento e abertura).

Pergunta: qual método (Shin, proporcional, potência) dá probabilidades mais
próximas da realidade? O empate está subestimado (cenário "empate x1,15")?
Isso decide a base do modelo com dados, não com 14 jogos.

Uso: python3 scripts/calibrar_mercado.py   (rode scripts/dados_fd.py antes)
"""

from __future__ import annotations

import csv
import glob
import math
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(RAIZ, "dados", "fd")


def f(x):
    try:
        v = float(x)
        return v if v > 1.0 else None
    except (TypeError, ValueError):
        return None


def jogos():
    """(liga, odds_fech, odds_abert|None, resultado) de todos os CSVs."""
    out = []
    for arq in sorted(glob.glob(os.path.join(DIR, "*.csv"))):
        nome = os.path.basename(arq)
        with open(arq, newline="", encoding="utf-8-sig", errors="ignore") as fh:
            for r in csv.DictReader(fh):
                res = r.get("FTR") or r.get("Res")
                if res not in ("H", "D", "A"):
                    continue
                fech = [f(r.get("AvgCH")), f(r.get("AvgCD")), f(r.get("AvgCA"))]
                ab = [f(r.get("AvgH")), f(r.get("AvgD")), f(r.get("AvgA"))]
                if None in fech:
                    continue
                liga = "BRA" if nome == "BRA.csv" else nome.split("_")[1][:-4]
                out.append((liga, fech, None if None in ab else ab, "1X2"["HDA".index(res)]))
    return out


def avaliar(js, chave, metodo, ajuste=None):
    ll = br = 0.0
    px = ox = 0.0
    n = 0
    for liga, fech, ab, res in js:
        o = fech if chave == "fech" else ab
        if o is None:
            continue
        p = metodo(o)
        if ajuste:
            p = ajuste(p)
        k = m.RES.index(res)
        ll += -math.log(max(p[k], 1e-9))
        br += sum((p[i] - (i == k)) ** 2 for i in range(3))
        px += p[1]
        ox += res == "X"
        n += 1
    return n, ll / n, br / n, px / n, ox / n


def main():
    js = jogos()
    if not js:
        print("Sem dados: rode scripts/dados_fd.py")
        return
    print(f"Jogos com odds médias de fechamento: {len(js)}\n")
    metodos = {"Shin": m.shin, "proporcional": m.proporcional, "potencia": m.potencia}
    for chave, rot in (("fech", "FECHAMENTO"), ("ab", "ABERTURA")):
        print(f"== {rot} ==")
        print(f"  {'método':<22} {'n':>6} {'log loss':>9} {'Brier':>7} {'P(X) prev.':>10} {'X real':>7}")
        for nome, fn in metodos.items():
            n, ll, br, px, ox = avaliar(js, chave, fn)
            print(f"  {nome:<22} {n:>6} {ll:9.4f} {br:7.4f} {100 * px:9.1f}% {100 * ox:6.1f}%")
        n, ll, br, px, ox = avaliar(js, chave, m.shin, m.empate_x)
        print(f"  {'Shin + empate x1,15':<22} {n:>6} {ll:9.4f} {br:7.4f} {100 * px:9.1f}% {100 * ox:6.1f}%")
        print()

    # Calibração do favorito por faixa (Shin, fechamento)
    print("== Calibração do favorito (Shin, fechamento) ==")
    fx = defaultdict(lambda: [0, 0, 0.0])
    for liga, fech, ab, res in js:
        p = m.shin(fech)
        k = max(range(3), key=lambda i: p[i])
        b = min(int(p[k] * 10), 9) * 10
        fx[b][0] += 1
        fx[b][1] += m.RES[k] == res
        fx[b][2] += p[k]
    for b in sorted(fx):
        n, ok, s = fx[b]
        print(f"  {b}-{b + 10}%: n={n:>5} | venceu {100 * ok / n:5.1f}% | previsto {100 * s / n:5.1f}%")

    # Por liga
    print("\n== Por liga (Shin, fechamento) ==")
    por = defaultdict(list)
    for j in js:
        por[j[0]].append(j)
    for liga, l in sorted(por.items()):
        n, ll, br, px, ox = avaliar(l, "fech", m.shin)
        print(f"  {liga:<4} n={n:>5} | log loss {ll:.4f} | P(X) prevista {100 * px:4.1f}% x real {100 * ox:4.1f}%")


if __name__ == "__main__":
    main()
