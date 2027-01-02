"""
Sugestões de volante do Claude para um concurso: as estruturas combinadas com o
João (06/11/2026) e os desdobres do Vovoteca no mesmo custo, para comparar.

Estruturas: 4D, 5D, 6D, 1D+3T, 3T, 4T, 5T, 2D+3T (4D+3T saiu: acima do teto, decisão do João em 06/11).
Jogos-base: 1D+3T (R$ 108) e 5T (R$ 486). 6D fica só para comparação (dominada no 1281).
Desdobres (códigos de Hamming perfeitos, ver metodologia/estudos §9):
  - 7 duplos desdobrados + 1 duplo fixo: 16 cartelas, R$ 64  (compara com 5D)
  - 4 triplos desdobrados + 1 triplo fixo: 9 cartelas, R$ 54  (compara com 3T)
  - 4 triplos desdobrados + 1 triplo fixo + 2 duplos fixos: 9 cartelas, R$ 216 (compara com 2D+3T)

Cartão único: maximin entre cenários (loteca_model.otimizar). Métricas no cenário base.
Desdobre: escolha de jogos por heurística + melhor translação do código;
P(14) e P(≥13) por Monte Carlo (os cartões de um desdobre não são independentes).

Uso:
  python3 scripts/sugestoes.py 1281            # imprime a tabela
  python3 scripts/sugestoes.py 1281 --json out.json   # grava para o banco do volante
"""
from __future__ import annotations

import argparse
import datetime as dt
import importlib
import itertools
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

R_ = "1X2"
ESTRUTURAS = [(4, 0), (5, 0), (6, 0), (1, 3), (0, 3), (0, 4), (0, 5), (2, 3)]  # 4D+3T (R$ 864) fora: acima do teto, João não autorizou (06/11/2026)
# Jogos-base: 1D+3T e 5T. O João trocou 6D por 1D+3T em 06/11/2026 (6D era dominada: R$ 128 e 0,196% x R$ 108 e 0,204%).
BASE = {(1, 3), (0, 5)}
TETO = 600.0
H7 = [tuple(int(b) for b in f"{x:07b}") for x in range(128)]
H7 = [w for w in H7 if (w[0] ^ w[2] ^ w[4] ^ w[6]) == 0 and (w[1] ^ w[2] ^ w[5] ^ w[6]) == 0 and (w[3] ^ w[4] ^ w[5] ^ w[6]) == 0]
H3 = [(0, 0, 0, 0), (0, 1, 1, 1), (0, 2, 2, 2), (1, 0, 1, 2), (1, 1, 2, 0), (1, 2, 0, 1), (2, 0, 2, 1), (2, 1, 0, 2), (2, 2, 1, 0)]


def simular(P, n=400_000, seed=7):
    rng = np.random.default_rng(seed)
    return (rng.random((n, 14))[:, :, None] > P.cumsum(1)[None]).sum(2)


def acertos(Y, cartoes):
    """Melhor nº de acertos entre os cartões (cada cartão = lista de 14 conjuntos)."""
    best = np.zeros(len(Y), int)
    for c in cartoes:
        h = np.zeros(len(Y), int)
        for i in range(14):
            h += np.isin(Y[:, i], list(c[i]))
        best = np.maximum(best, h)
    return best


def marcas(covs):
    return {str(i + 1): "".join(R_[k] for k in sorted(cv)) for i, cv in enumerate(covs)}


def cartao_unico(cens, base, D, T, par, mult, arrec, acum=0.0):
    r = m.otimizar(cens, D, T, par, top=1)[0]
    covs = [m.cobertura(base[i], r.tipos[i], par.get(i + 1)) for i in range(14)]
    mt = m.metricas_cartao(base, covs)
    ev = m.premio_esperado(base, mult, covs, arrec, acum, n_sims=120_000) if mult else None
    comb = 2 ** D * 3 ** T
    return {"tipo": "cartao", "estrutura": f"{D}D+{T}T" if D and T else (f"{D}D" if D else f"{T}T"),
            "D": D, "T": T, "cartelas": 1, "comb": comb, "custo": comb * m.PRECO,
            "p14": mt["P14"], "p13": mt["P>=13"], "e13": mt["E13"], "pior": r.pior,
            "retorno": ev["retorno_por_real"] if ev else None, "marcas": marcas(covs)}


def ordem(p):
    return list(np.argsort(-np.array(p)))


def desdobre(base, Y, n_des, tipo, fixos_t=0, fixos_d=0):
    """tipo 'D' (Hamming binário 7) ou 'T' (Hamming ternário 4). Heurística de escolha dos jogos."""
    P = np.array(base)
    o = [ordem(p) for p in base]
    fav = lambda i: P[i][o[i][0]]  # noqa: E731
    ganho_d = lambda i: P[i][o[i][1]] / P[i][o[i][0]]  # noqa: E731
    jogos = list(range(14))
    if tipo == "T":
        incertos = sorted(jogos, key=fav)               # menor favorito primeiro
        des = incertos[:n_des]; tfix = incertos[n_des:n_des + fixos_t]
        resto = [i for i in jogos if i not in des + tfix]
        dfix = sorted(resto, key=lambda i: -ganho_d(i))[:fixos_d]
        code, k = H3, 3
    else:
        cand = sorted(jogos, key=lambda i: -ganho_d(i))
        dfix = cand[:fixos_d]; des = cand[fixos_d:fixos_d + n_des]; tfix = []
        code, k = H7, 2
    melhor = None
    for sh in itertools.product(range(k), repeat=len(des)):
        s = sum(math.prod(P[g][o[g][(c[j] + sh[j]) % k]] for j, g in enumerate(des)) for c in code)
        if melhor is None or s > melhor[0]:
            melhor = (s, sh)
    cartoes = []
    for c in code:
        cart = []
        for i in jogos:
            if i in des:
                j = des.index(i); cart.append({o[i][(c[j] + melhor[1][j]) % k]})
            elif i in tfix:
                cart.append({0, 1, 2})
            elif i in dfix:
                cart.append({o[i][0], o[i][1]})
            else:
                cart.append({o[i][0]})
        cartoes.append(cart)
    h = acertos(Y, cartoes)
    comb_cart = 3 ** len(tfix) * 2 ** len(dfix)
    nome = (f"desdobre {n_des}{'T' if tipo == 'T' else 'D'}"
            + (f" + {len(tfix)}T fixo" if tfix else "") + (f" + {len(dfix)}D fixo" if dfix else ""))
    return {"tipo": "desdobre", "estrutura": nome, "cartelas": len(cartoes), "comb": len(cartoes) * comb_cart,
            "custo": len(cartoes) * comb_cart * m.PRECO, "p14": float((h == 14).mean()), "p13": float((h >= 13).mean()),
            "e13": None, "pior": None, "retorno": None,
            "jogos": {"desdobrados": [g + 1 for g in des], "triplo_fixo": [g + 1 for g in tfix],
                      "duplo_fixo": [g + 1 for g in dfix]},
            "cartoes": [marcas(c) for c in cartoes]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("concurso", type=int)
    ap.add_argument("--arrecadacao", type=float, default=2_000_000, help="arrecadação estimada (R$); mesmo padrão do fronteira.py")
    ap.add_argument("--acumulado", type=float, default=0.0, help="acumulado do 14 (R$), já líquido de IR")
    ap.add_argument("--json")
    a = ap.parse_args()
    L = importlib.import_module(f"loteca_{a.concurso}")
    cens = L.cenarios()
    base = cens["base (Shin+AJ)"]
    par = getattr(L, "PAR", {})
    _m = getattr(L, "MULTIDAO", None)
    mult = [[x / 100 for x in _m[i + 1]] for i in range(14)] if _m and all(isinstance(x, (int, float)) for v in _m.values() for x in v) else None
    Y = simular(np.array(base))
    linhas = [cartao_unico(cens, base, D, T, par, mult, a.arrecadacao, a.acumulado) for D, T in ESTRUTURAS]
    linhas += [desdobre(base, Y, 7, "D", fixos_d=1), desdobre(base, Y, 4, "T", fixos_t=1),
               desdobre(base, Y, 4, "T", fixos_t=1, fixos_d=2)]
    for l in linhas:
        l["base"] = (l.get("D"), l.get("T")) in BASE
        l["acima_teto"] = l["custo"] > TETO
        l["dominada"] = any(o["custo"] <= l["custo"] and o["p14"] > l["p14"] and o is not l for o in linhas)
    linhas.sort(key=lambda l: (l["custo"], -l["p14"]))
    print(f"Concurso {a.concurso} — sugestões (mercado base; cartão por maximin)\n")
    print(f"{'estrutura':<32} {'cart':>4} {'custo':>7} {'P(14)':>8} {'1 em':>7} {'P(>=13)':>8} {'retorno':>8}  obs")
    for l in linhas:
        obs = " ".join(x for x in ("★ BASE" if l["base"] else "", "ACIMA DO TETO" if l["acima_teto"] else "",
                                   "dominada" if l["dominada"] else "") if x)
        ret = f"{100 * l['retorno']:.0f}%" if l["retorno"] is not None else "-"
        print(f"{l['estrutura']:<32} {l['cartelas']:>4} {l['custo']:7.0f} {100 * l['p14']:7.3f}% {1 / l['p14']:7.0f} "
              f"{100 * l['p13']:7.2f}% {ret:>8}  {obs}")
    if a.json:
        out = {"concurso": a.concurso, "atualizado": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"),
               "premissas": "mercado base (consenso de fontes, Shin); jogos independentes; desdobre por Monte Carlo 400 mil; "
                            "retorno = E[prêmio]/custo com multidão Loteca e arrecadação estimada",
               "linhas": linhas}
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, default=float)
        print(f"\nGravado em {a.json}")


if __name__ == "__main__":
    main()
