"""
Tabela de classificação calculada a partir dos resultados (football-data.co.uk),
em qualquer data: posição, pontos, V-E-D, saldo, últimos 5, campanha em casa e fora.
E um teste da heurística do João: "apostar em quem está na frente na tabela".

Uso:
  python3 scripts/tabela.py --liga SP1 --data 2026-11-08            # tabela antes da data
  python3 scripts/tabela.py --teste                                  # testa "quem está na frente" x mercado
  python3 scripts/tabela.py --times SP1:"Ath Madrid":"Barcelona" ... # linhas dos times de um jogo
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
from modelo_dc import carregar, TEMPORADA  # noqa: E402  (mesmo leitor de CSV)


def temporada_de(liga, d):
    """Início da temporada: europeias em 1º/jul; Brasil em 1º/jan."""
    if liga == "BRA":
        return dt.date(d.year, 1, 1)
    return dt.date(d.year if d.month >= 7 else d.year - 1, 7, 1)


def temporada_alvo(jogos, liga, ate):
    """Temporada oficial do jogo mais recente antes de `ate` (coluna Season / arquivo)."""
    ant = [j for j in jogos if j[0] < ate]
    if not ant:
        return None
    d, h, a = ant[-1][0], ant[-1][1], ant[-1][2]
    return TEMPORADA.get((liga, d, h, a))


def tabela(jogos, liga, ate):
    """Classificação com jogos da temporada OFICIAL (não por data) anteriores a `ate`.
    Corrige temporadas que atravessam o ano civil (ex.: Brasileirão 2020 jogado em 2021)."""
    alvo = temporada_alvo(jogos, liga, ate)
    ini = temporada_de(liga, ate)
    t = defaultdict(lambda: {"J": 0, "V": 0, "E": 0, "D": 0, "GP": 0, "GC": 0, "ult": [],
                             "casa": [0, 0, 0, 0, 0], "fora": [0, 0, 0, 0, 0]})
    for d, h, a, gh, ga, _ in jogos:
        if d >= ate:
            continue
        if alvo is not None:
            if TEMPORADA.get((liga, d, h, a)) != alvo:
                continue
        elif d < ini:
            continue
        for time_, gp, gc, lado in ((h, gh, ga, "casa"), (a, ga, gh, "fora")):
            r = "V" if gp > gc else ("E" if gp == gc else "D")
            x = t[time_]
            x["J"] += 1; x[r] += 1; x["GP"] += gp; x["GC"] += gc
            x["ult"].append(r)
            c = x[lado]; c[0] += r == "V"; c[1] += r == "E"; c[2] += r == "D"; c[3] += gp; c[4] += gc
    linhas = []
    for nome, x in t.items():
        pts = 3 * x["V"] + x["E"]
        linhas.append({"time": nome, "pts": pts, "saldo": x["GP"] - x["GC"], **x, "ult5": "".join(x["ult"][-5:])})
    linhas.sort(key=lambda r: (-r["pts"], -r["saldo"], -r["GP"], r["time"]))
    for i, r in enumerate(linhas, 1):
        r["pos"] = i
    return linhas


def linha_txt(r):
    c, f = r["casa"], r["fora"]
    return (f"{r['pos']}º · {r['pts']} pts em {r['J']} jogos ({r['V']}V {r['E']}E {r['D']}D, saldo {r['saldo']:+d}) · "
            f"últimos 5: {r['ult5']} · em casa {c[0]}V {c[1]}E {c[2]}D ({c[3]}-{c[4]}) · fora {f[0]}V {f[1]}E {f[2]}D ({f[3]}-{f[4]})")


def teste(ligas, desde, min_jogos=6):
    """'Quem está na frente' x favorito do mercado (odds médias de fechamento, Shin)."""
    tot = defaultdict(int)
    for liga in ligas:
        js = carregar(liga)
        cache = {}
        for d, h, a, gh, ga, o in js:
            if d < desde or not o:
                continue
            if d not in cache:
                cache[d] = {r["time"]: r for r in tabela(js, liga, d)}
            tb = cache[d]
            if h not in tb or a not in tb or min(tb[h]["J"], tb[a]["J"]) < min_jogos:
                continue
            res = 0 if gh > ga else (1 if gh == ga else 2)
            frente = 0 if tb[h]["pos"] < tb[a]["pos"] else 2
            p = m.shin(o)
            fav = max(range(3), key=lambda i: p[i])
            tot["n"] += 1
            tot["frente_ok"] += res == frente
            tot["fav_ok"] += res == fav
            tot["p_frente"] += p[frente]
            if frente != fav:
                tot["disc"] += 1
                tot["disc_frente"] += res == frente
                tot["disc_fav"] += res == fav
                tot["disc_p_frente"] += p[frente]
            if res == 1:
                tot["empates"] += 1
    n = tot["n"]
    if not n:
        print("Sem dados.")
        return
    print(f"Jogos testados: {n} (desde {desde}, times com ≥ {min_jogos} jogos na temporada)\n")
    print(f"  'Quem está na frente' acertou: {100 * tot['frente_ok'] / n:5.1f}%  (o mercado dava {100 * tot['p_frente'] / n:4.1f}%)")
    print(f"  'Favorito do mercado' acertou: {100 * tot['fav_ok'] / n:5.1f}%")
    print(f"  Empates (nenhuma das duas regras pega): {100 * tot['empates'] / n:4.1f}%")
    d = tot["disc"]
    print(f"\n  As duas regras DISCORDAM em {d} jogos ({100 * d / n:.1f}%):")
    if d:
        print(f"    venceu quem está na frente: {100 * tot['disc_frente'] / d:5.1f}% (mercado dava {100 * tot['disc_p_frente'] / d:4.1f}%)")
        print(f"    venceu o favorito do mercado: {100 * tot['disc_fav'] / d:5.1f}%")


def h2h(jogos, casa, fora, ate, n=10):
    """Últimos n confrontos de liga entre os dois (qualquer mando) antes de `ate`."""
    cj = [j for j in jogos if j[0] < ate and {j[1], j[2]} == {casa, fora}][-n:]
    v = {casa: 0, fora: 0, "E": 0}
    over = btts = 0
    for d, h, a, gh, ga, _ in cj:
        if gh == ga:
            v["E"] += 1
        else:
            v[h if gh > ga else a] += 1
        over += gh + ga > 2
        btts += gh > 0 and ga > 0
    return cj, v, over, btts


def teste_h2h(ligas, desde, n=5, min_conf=3):
    """'Quem domina o confronto direto' (mais vitórias nos últimos n) x mercado."""
    tot = defaultdict(int)
    for liga in ligas:
        js = carregar(liga)
        for d, h, a, gh, ga, o in js:
            if d < desde or not o:
                continue
            cj, v, *_ = h2h(js, h, a, d, n)
            if len(cj) < min_conf or v[h] == v[a]:
                continue
            res = 0 if gh > ga else (1 if gh == ga else 2)
            dom = 0 if v[h] > v[a] else 2
            p = m.shin(o)
            tot["n"] += 1; tot["ok"] += res == dom; tot["p"] += p[dom]
            fav = max(range(3), key=lambda i: p[i])
            if dom != fav:
                tot["disc"] += 1; tot["disc_ok"] += res == dom; tot["disc_p"] += p[dom]
    n_ = tot["n"]
    print(f"\nTeste do TABU (quem venceu mais nos últimos {n} confrontos de liga, ≥ {min_conf} confrontos): {n_} jogos")
    if n_:
        print(f"  quem domina o confronto venceu {100 * tot['ok'] / n_:5.1f}% | o mercado já dava {100 * tot['p'] / n_:4.1f}%")
        d = tot["disc"]
        if d:
            print(f"  quando contraria o favorito do mercado ({d} jogos): venceu {100 * tot['disc_ok'] / d:5.1f}% | mercado dava {100 * tot['disc_p'] / d:4.1f}%")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--liga")
    ap.add_argument("--data", default=dt.date.today().isoformat())
    ap.add_argument("--teste", action="store_true")
    ap.add_argument("--desde", default="2012-01-01")
    ap.add_argument("--times", nargs="*", help='LIGA:CASA:FORA')
    a = ap.parse_args()
    ate = dt.date.fromisoformat(a.data)
    if a.teste:
        teste(["E0", "E1", "SP1", "I1", "F1", "D1", "BRA"], dt.date.fromisoformat(a.desde))
        teste_h2h(["E0", "E1", "SP1", "I1", "F1", "D1", "BRA"], dt.date.fromisoformat(a.desde))
    if a.liga:
        for r in tabela(carregar(a.liga), a.liga, ate):
            print(f"{r['pos']:>2} {r['time']:<18} {linha_txt(r)}")
    for spec in a.times or []:
        liga, casa, fora = spec.split(":")
        tb = {r["time"]: r for r in tabela(carregar(liga), liga, ate)}
        for t_ in (casa, fora):
            print(f"{t_}: {linha_txt(tb[t_]) if t_ in tb else 'não encontrado'}")
        cj, v, over, btts = h2h(carregar(liga), casa, fora, ate)
        print(f"H2H (liga, últimos {len(cj)}): {casa} {v[casa]}V · {v['E']}E · {fora} {v[fora]}V · mais de 2,5 gols {over}/{len(cj)} · ambos marcam {btts}/{len(cj)}")
        for d, h, a_, gh, ga, _ in cj[::-1]:
            print(f"   {d.strftime('%d/%m/%Y')} {h} {gh}x{ga} {a_}")


if __name__ == "__main__":
    main()
