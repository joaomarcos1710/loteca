#!/usr/bin/env python3
"""Loteca 1277 - otimizacao de coberturas (mesma metodologia do 1275).
Premissas: probabilidades do mercado sem margem; jogos independentes; R$ 2,00 por combinacao.
"""
import itertools, math

NAMES = ["Barcelona x Real Madrid", "Internacional x Botafogo", "Mirassol x Sao Paulo",
         "Vitoria x Athletico-PR", "Atletico-GO x Novorizontino", "Sao Bernardo x Vila Nova",
         "Palmeiras x Bragantino", "Vasco x Corinthians", "CRB x Londrina",
         "Chapecoense x Fluminense", "Santos x Bahia", "Athletic x Getafe",
         "Lecce x Juventus", "Celta x Betis"]

# Guia da Loteria, "favoritos", atualizado 23/10 08h00 (mercado sem margem, %)
MKT23 = [(60,16,24),(49,25,26),(41,29,30),(37,29,34),(37,29,34),(33,31,36),(63,21,16),
         (58,24,19),(72,18,10),(22,26,53),(50,25,25),(62,23,16),(12,23,66),(32,28,41)]
# Guia da Loteria, "palpites", odds medias de 22/10 08h28
ODDS22 = [(1.66,5.88,3.78),(1.79,3.69,3.91),(2.23,3.35,3.33),(2.57,3.33,2.79),(2.49,3.32,2.84),
          (2.89,3.06,2.62),(1.56,4.30,5.59),(1.67,3.93,5.03),(1.41,4.65,7.06),(4.27,3.65,1.85),
          (1.93,3.78,3.75),(1.65,4.07,5.45),(8.22,4.36,1.45),(2.90,3.54,2.46)]
# ValorFinal (rating + Poisson, sem lesoes), calculado 18/10 00h07
VF = {7: (44.5,25.4,30.1), 10: (40.7,25.7,33.6)}  # indices 0-based: jogo 8 e jogo 11

def norm(p):
    s = sum(p); return [x/s for x in p]

def shin(odds):
    pi = [1/o for o in odds]; b = sum(pi)
    f = lambda z: [(math.sqrt(z*z+4*(1-z)*p*p/b)-z)/(2*(1-z)) for p in pi]
    lo, hi = 0.0, 0.5
    for _ in range(200):
        z = (lo+hi)/2
        if sum(f(z)) > 1: lo = z
        else: hi = z
    return norm(f(z))

def boost_draw(p, d): return norm([p[0], p[1]*d, p[2]])

base = [norm(p) for p in MKT23]
sc = {
    "S1 mercado 23/10 (base)": base,
    "S2 Shin odds 22/10": [shin(o) for o in ODDS22],
    "S3 base + empate x1,15": [boost_draw(p, 1.15) for p in base],
    "S4 base c/ ValorFinal 50% nos jogos 8 e 11": [
        norm([(a+b/100)/2 for a, b in zip(p, VF[i])]) if i in VF else p for i, p in enumerate(base)],
}

def top(p, k): return sorted(range(3), key=lambda j: -p[j])[:k]

def metrics(cov, P):
    c = [sum(P[i][j] for j in cov[i]) for i in range(14)]
    k = [len(cov[i]) for i in range(14)]
    p14 = math.prod(c)
    p13 = p14*(1+sum((1-x)/x for x in c))
    e13 = p14*(sum(x-1 for x in k)+sum(k[i]*(1-c[i])/c[i] for i in range(14)))
    combos = math.prod(k)
    return dict(p14=p14, p13=p13, e13=e13, combos=combos, cost=2*combos)

def best(P, t, d, n=1):
    res = []
    ids = range(14)
    for T in itertools.combinations(ids, t):
        rest = [i for i in ids if i not in T]
        for D in itertools.combinations(rest, d):
            cov = [[0,1,2] if i in T else top(P[i],2) if i in D else top(P[i],1) for i in ids]
            res.append((metrics(cov, P)["p14"], T, D, cov))
    res.sort(key=lambda r: -r[0])
    return res[:n]

O = "1X2"
def fmt(cov): return " ".join(f"{i+1}:{''.join(O[j] for j in sorted(c))}" for i, c in enumerate(cov))
def one_in(x): return f"1 em {1/x:,.0f}".replace(",", ".")

if __name__ == "__main__":
    print("== probabilidades por cenario (1/X/2 %) ==")
    for i in range(14):
        print(f"{i+1:>2} {NAMES[i]:<28}" + " | ".join("/".join(f"{100*v:4.1f}" for v in sc[s][i]) for s in sc))
    print("\n== ganho de duplo (1+p2/p1) e triplo (1/p1) por jogo, cenario base ==")
    rows = []
    for i, p in enumerate(base):
        s = sorted(p, reverse=True)
        rows.append((i+1, NAMES[i], s[0], s[0]+s[1], 1+s[1]/s[0], 1/s[0], (1)/(s[0]+s[1])))
    for r in sorted(rows, key=lambda r: -r[4]):
        print(f"{r[0]:>2} {r[1]:<28} top {100*r[2]:4.1f}% | top2 {100*r[3]:4.1f}% | x duplo {r[4]:.2f} | x triplo(vs seco) {r[5]:.2f} | x triplo(vs duplo) {r[6]:.2f}")
    structs = [("A 6 duplos", 0, 6), ("B 5 triplos", 5, 0), ("ref 6D+1T", 1, 6), ("ref 3T+3D", 3, 3), ("ref 4T+1D", 4, 1)]
    print("\n== otimo por estrutura e cenario ==")
    chosen = {}
    for name, P in sc.items():
        print(f"\n{name}")
        for lab, t, d in structs:
            r = best(P, t, d)[0]
            m = metrics(r[3], P)
            chosen[(name, lab)] = r[3]
            print(f"  {lab:<12} R$ {m['cost']:>4.0f} P14 {100*m['p14']:.3f}% ({one_in(m['p14'])}) P>=13 {100*m['p13']:5.2f}% E[#13] {m['e13']:.3f} | {fmt(r[3])}")
    print("\n== cartoes do cenario base avaliados em todos os cenarios (robustez) ==")
    for lab, t, d in structs:
        cov = chosen[("S1 mercado 23/10 (base)", lab)]
        vals = [metrics(cov, P)["p14"] for P in sc.values()]
        bests = [metrics(chosen[(n, lab)], sc[n])["p14"] for n in sc]
        print(f"{lab:<12} " + " | ".join(f"{100*v:.3f}% (otimo {100*b:.3f}%)" for v, b in zip(vals, bests)))
    print("\n== top 5 de cada estrutura permitida (cenario base) ==")
    for lab, t, d in structs[:2]:
        for r in best(base, t, d, 5):
            print(f"  {lab:<12} P14 {100*r[0]:.3f}% | {fmt(r[3])}")
