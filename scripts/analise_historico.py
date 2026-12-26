"""
Análise do histórico oficial da Loteca (dados/historico_loteca.csv, gerado por
scripts/historico.py a partir da API da Caixa).

Responde, com milhares de jogos em vez de 14:
  1. Taxas-base reais de 1 / X / 2 (o projeto usa 45/26/29 — confere?), por época
     e por tipo de jogo (brasileiro x estrangeiro).
  2. Quantos empates e "zebras de placar" um concurso costuma ter (distribuição
     do nº de vitórias do mandante, empates e visitantes por concurso).
  3. Com que frequência a 1ª faixa acumula e quantos ganhadores de 13 aparecem —
     base para a regra "sem 14, o prêmio vai para os 13".
  4. Ganhadores de 14 por R$ 1 milhão arrecadado: medida relativa de quão
     "previsível para a multidão" foi o concurso (sem depender do preço da época).

Uso: python3 scripts/analise_historico.py [--desde 1000]
"""

from __future__ import annotations

import argparse
import csv
import os
from collections import Counter, defaultdict

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(RAIZ, "dados", "historico_loteca.csv")


def num(x, tipo=float):
    try:
        return tipo(x)
    except (TypeError, ValueError):
        return None


def carregar(desde=1):
    with open(ARQ, newline="", encoding="utf-8") as f:
        linhas = [r for r in csv.DictReader(f) if int(r["concurso"]) >= desde]
    concursos = defaultdict(list)
    for r in linhas:
        concursos[int(r["concurso"])].append(r)
    return dict(sorted(concursos.items()))


UFS = {"AC", "AL", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA", "PB", "PR",
       "PE", "PI", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"}


def _flags_ignorados():
    """Concursos em que o icSorteioResultado da API está comprovadamente errado (config/anomalias_api.csv)."""
    arq = os.path.join(RAIZ, "config", "anomalias_api.csv")
    if not os.path.exists(arq):
        return set()
    with open(arq, newline="", encoding="utf-8") as f:
        return {r["concurso"] for r in csv.DictReader(f)
                if r["campo"] == "icSorteioResultado" and r["acao"] == "ignorar_flag"}


FLAGS_IGNORADOS = _flags_ignorados()
PLACARES_SORTEIO = {"1x0", "0x0", "0x1"}   # codificação sintética da Caixa: coluna 1, X, 2


def sorteado(j):
    """Resultado por sorteio (jogo não disputado). Respeita icSorteioResultado, exceto
    nos concursos com flag comprovadamente errado (config/anomalias_api.csv)."""
    if str(j.get("concurso")) in FLAGS_IGNORADOS:
        return False
    return str(j.get("ic_sorteio", "")).strip() in ("1", "True", "true")


def taxas(jogos):
    """Taxas 1/X/2 de jogos realmente disputados (exclui resultado por sorteio da Caixa)."""
    c = Counter(j["resultado"] for j in jogos if j["resultado"] in ("1", "X", "2") and not sorteado(j))
    n = sum(c.values()) or 1
    return n, [c["1"] / n, c["X"] / n, c["2"] / n]


def pct(v):
    return f"{100 * v:5.1f}%"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--desde", type=int, default=1)
    a = ap.parse_args()
    C = carregar(a.desde)
    if not C:
        print("Sem dados. Rode scripts/historico.py antes.")
        return
    todos = [j for js in C.values() for j in js]
    print(f"Concursos: {len(C)} ({min(C)}–{max(C)}) | jogos: {len(todos)}\n")

    # 1. Taxas-base
    print("1) Taxas-base 1 / X / 2  (referência do projeto: 45 / 26 / 29)")
    n, t = taxas(todos)
    print(f"   geral            n={n:>6} | {pct(t[0])} {pct(t[1])} {pct(t[2])}")
    for ini in range(1, max(C) + 1, 200):
        js = [j for c, l in C.items() if ini <= c < ini + 200 for j in l]
        if js:
            n, t = taxas(js)
            print(f"   {ini:>4}–{ini + 199:<5}       n={n:>6} | {pct(t[0])} {pct(t[1])} {pct(t[2])}")
    sor = sum(sorteado(j) for j in todos)
    print(f"   (excluídos {sor} jogos com resultado por sorteio da Caixa)")
    br = [j for j in todos if (j["uf_pais_mandante"] or "") in UFS and (j["uf_pais_visitante"] or "") in UFS]
    ex = [j for j in todos if j not in br]
    for nome, js in (("brasileiros (UF)", br), ("com estrangeiro", ex)):
        if js:
            n, t = taxas(js)
            print(f"   {nome:<16} n={n:>6} | {pct(t[0])} {pct(t[1])} {pct(t[2])}")
    recentes = [j for c, l in C.items() if c > max(C) - 100 for j in l]
    n, t = taxas(recentes)
    print(f"   últimos 100      n={n:>6} | {pct(t[0])} {pct(t[1])} {pct(t[2])}")

    # 2. Distribuição por concurso
    incompletos = [c for c, l in C.items() if len(l) != 14]
    print(f"\n2) Por concurso (média e faixa de 80% central; {len(incompletos)} concursos sem 14 jogos ficam de fora: {incompletos})")
    for r, nome in (("1", "vitórias do mandante"), ("X", "empates"), ("2", "vitórias do visitante")):
        xs = sorted(sum(j["resultado"] == r for j in l) for l in C.values() if len(l) == 14)
        if xs:
            m = sum(xs) / len(xs)
            print(f"   {nome:<22} média {m:4.1f} | p10 {xs[len(xs) // 10]} – p90 {xs[9 * len(xs) // 10]}")

    # 3. Acúmulo e 13
    print("\n3) Premiação")
    g14 = [num(l[0]["ganhadores_14"], int) for l in C.values()]
    g13 = [num(l[0]["ganhadores_13"], int) for l in C.values()]
    v14 = [x for x in g14 if x is not None]
    if v14:
        zero = sum(x == 0 for x in v14)
        print(f"   1ª faixa acumulou (0 ganhadores de 14): {zero}/{len(v14)} = {pct(zero / len(v14))}")
        print(f"   ganhadores de 14 quando houve: mediana {sorted(x for x in v14 if x)[len([x for x in v14 if x]) // 2] if any(v14) else '-'}")
    v13 = sorted(x for x in g13 if x is not None)
    if v13:
        print(f"   ganhadores de 13: mediana {v13[len(v13) // 2]} | p10 {v13[len(v13) // 10]} – p90 {v13[9 * len(v13) // 10]}")
    rec = [l[0] for c, l in C.items() if c > max(C) - 100]
    zr = sum(num(r["ganhadores_14"], int) == 0 for r in rec)
    print(f"   últimos 100: acumulou {zr}/{len(rec)}")

    # 4. Ganhadores por R$ 1 mi arrecadado (concursos recentes com arrecadação)
    print("\n4) Ganhadores de 14 por R$ 1 mi arrecadado (últimos 100 concursos)")
    pts = []
    for r in rec:
        arr, g = num(r["arrecadacao"]), num(r["ganhadores_14"], int)
        if arr and g is not None:
            pts.append(g / (arr / 1e6))
    if pts:
        s = sorted(pts)
        print(f"   mediana {s[len(s) // 2]:.2f} | p90 {s[9 * len(s) // 10]:.2f} | máx {s[-1]:.1f}")
    print("\nObs.: o histórico não tem odds; para medir o mercado no passado é preciso cruzar com football-data.co.uk.")


if __name__ == "__main__":
    main()
