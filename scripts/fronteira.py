"""
Fronteira de estruturas: TODAS as combinações de duplos (D) e triplos (T) com
custo até o teto (padrão R$ 486 = 5 triplos), cada uma com o melhor cartão.

Para cada estrutura (D, T):
  - cartão ótimo no cenário base, por programação dinâmica exata (P(14) é um
    produto, então maximizar a soma dos logs das coberturas é exato);
  - P(14), P(>=13), E[#13] no base e P(14) no pior cenário (sensibilidade);
  - custo, P(14) por R$ 100 e custo marginal de cada ponto de P(14).

Uso: python3 scripts/fronteira.py 1281 [--teto 486]
"""

from __future__ import annotations

import argparse
import importlib
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402


def melhor_cartao(base, D, T, par=None):
    """DP exata: escolhe quais jogos levam duplo/triplo para maximizar P(14) base."""
    par = par or {}
    n = len(base)
    covs = []
    for i, p in enumerate(base):
        opts = {}
        for tipo in ("S", "D", "T"):
            cv = m.cobertura(p, tipo, par.get(i + 1))
            opts[tipo] = (math.log(sum(p[k] for k in cv)), cv)
        covs.append(opts)
    NEG = -1e18
    best = {(0, 0): (0.0, [])}
    for i in range(n):
        nxt = {}
        for (d, t), (v, esc) in best.items():
            for tipo, (lv, cv) in covs[i].items():
                nd, nt = d + (tipo == "D"), t + (tipo == "T")
                if nd > D or nt > T:
                    continue
                cand = v + lv
                if cand > nxt.get((nd, nt), (NEG,))[0]:
                    nxt[(nd, nt)] = (cand, esc + [(tipo, cv)])
        best = nxt
    v, esc = best[(D, T)]
    return [e[0] for e in esc], [e[1] for e in esc]


def estruturas(teto):
    out = []
    for T in range(0, 7):
        for D in range(0, 10):
            if D + T == 0 or not m.estrutura_valida(D, T):
                continue
            comb = 2 ** D * 3 ** T
            if comb * m.PRECO <= teto:
                out.append((D, T, comb))
    return sorted(out, key=lambda x: x[2])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("concurso", type=int)
    ap.add_argument("--teto", type=float, default=600)
    a = ap.parse_args()
    L = importlib.import_module(f"loteca_{a.concurso}")
    cens = L.cenarios() if hasattr(L, "cenarios") else m.cenarios(L.ODDS, L.AJ)
    base = cens["base (Shin+AJ)"]
    par = getattr(L, "PAR", {})
    linhas = []
    for D, T, comb in estruturas(a.teto):
        tipos, covs = melhor_cartao(base, D, T, par)
        mt = m.metricas_cartao(base, covs)
        pior = min(math.prod(sum(p[k] for k in cv) for p, cv in zip(ps, covs)) for ps in cens.values())
        custo = comb * m.PRECO
        cart = " ".join(f"{i + 1}{t}" for i, t in enumerate(tipos) if t != "S")
        linhas.append((D, T, comb, custo, mt["P14"], pior, mt["P>=13"], mt["E13"], cart))

    print(f"Concurso {a.concurso} — todas as estruturas até R$ {a.teto:.0f} (cartão ótimo no cenário base)\n")
    print(f"{'D':>2} {'T':>2} {'comb':>5} {'custo':>8} {'P(14)':>8} {'1 em':>7} {'pior':>7} {'P(>=13)':>8} "
          f"{'P14/R$100':>10} {'R$ por +0,1pp':>13}  cartão")
    ant = None
    for D, T, comb, custo, p14, pior, pge, e13, cart in linhas:
        marg = ""
        if ant and p14 > ant[1]:
            marg = f"{(custo - ant[0]) / ((p14 - ant[1]) * 1000):13.0f}"
        print(f"{D:>2} {T:>2} {comb:>5} {custo:8.0f} {100 * p14:7.3f}% {1 / p14:7.0f} {100 * pior:6.3f}% "
              f"{100 * pge:7.2f}% {100 * p14 / custo * 100:10.4f} {marg:>13}  {cart}")
        ant = (custo, p14)

    # Estruturas dominadas: existe outra mais barata (ou igual) com P(14) maior ou igual
    dom = [l for l in linhas if any(o[3] <= l[3] and o[4] > l[4] for o in linhas if o is not l)]
    print(f"\nDominadas (há opção mais barata com P(14) maior): "
          + (", ".join(f"{d}D{t}T" for d, t, *_ in dom) or "nenhuma"))
    print("Premissas: jogos independentes; P(14) estimada pelo mercado (Shin + AJ). Valor esperado é negativo em todas.")


if __name__ == "__main__":
    main()
