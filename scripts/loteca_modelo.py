#!/usr/bin/env python3
"""
Loteca - auditoria e otimizacao de coberturas (reproduzivel).

Uso:  python3 loteca_modelo.py

Premissas do modelo (todas sao PREMISSAS, nenhuma foi validada com historico):
  P1. As probabilidades dos 1/X/2 vem das odds medias convertidas em probabilidade
      depois de remover a margem da casa (metodos: proporcional, potencia, Shin).
  P2. Os 14 jogos sao independentes.
  P3. O preco oficial por combinacao simples e R$ 2,00 (aposta minima = 1 duplo = R$ 4,00).
  P4. Premiacao: 55% da arrecadacao; 70% desse valor para 14 acertos; 10% para 13 acertos;
      10% acumulam para 14 acertos nos concursos final 0/5; 10% para concursos especiais.

Definicoes:
  C_i  = massa de probabilidade dos resultados cobertos no jogo i (seco=1 resultado,
         duplo=2, triplo=3 -> C=1).
  P14  = prod_i C_i                                  (todos os jogos cobertos)
  P>=13 = P(no maximo 1 jogo fora da cobertura)
        = P14 * (1 + sum_i (1-C_i)/C_i)
  E[#apostas simples com 13 acertos] = P14 * [ sum_i (k_i-1) + sum_i k_i*(1-C_i)/C_i ]
        (k_i = numero de resultados cobertos no jogo i)
"""
import itertools
import math

# ---------------------------------------------------------------------------
# Dados: odds medias (Vovoteca, coletadas em 12/10/2026 antes dos jogos da semana)
# (n, jogo, odd 1, odd X, odd 2, % Vovoteca 1, % X, % 2)
# ---------------------------------------------------------------------------
GAMES = [
    (1, "Bahia x Flamengo", 2.80, 3.33, 2.36, 33, 28, 39),
    (2, "Botafogo x Chapecoense", 1.40, 4.50, 7.00, 68, 20, 12),
    (3, "Atletico-MG x Coritiba", 1.42, 4.20, 7.00, 67, 21, 12),
    (4, "Athletico-PR x Palmeiras", 2.80, 3.20, 2.42, 33, 29, 38),
    (5, "Sao Paulo x Vasco", 2.12, 3.50, 3.10, 44, 26, 30),
    (6, "Leeds x Manchester United", 2.40, 3.60, 2.60, 39, 25, 36),
    (7, "Nottingham Forest x Arsenal", 6.00, 3.60, 1.57, 14, 25, 61),
    (8, "Milan x Atalanta", 1.80, 3.50, 4.20, 53, 26, 21),
    (9, "Gremio x Cruzeiro", 3.10, 3.25, 2.16, 30, 27, 43),
    (10, "Fluminense x Santos", 2.22, 3.25, 3.10, 41, 29, 30),
    (11, "Vila Nova x Novorizontino", 2.85, 3.25, 2.43, 33, 28, 39),
    (12, "Juventus x Lazio", 1.60, 3.75, 5.33, 60, 24, 16),
    (13, "Remo x Bragantino", 2.85, 3.40, 2.30, 33, 28, 39),
    (14, "Real Madrid x Sevilla", 1.23, 6.00, 10.00, 77, 13, 10),
]
OUT = ["1", "X", "2"]
PRICE_PER_COMBO = 2.00
TOTAL_COMBOS = 3 ** 14

# ---------------------------------------------------------------------------
# Remocao da margem
# ---------------------------------------------------------------------------
def norm_proportional(odds):
    inv = [1 / o for o in odds]
    s = sum(inv)
    return [v / s for v in inv]


def norm_power(odds):
    inv = [1 / o for o in odds]
    lo, hi = 0.5, 3.0
    for _ in range(200):
        k = (lo + hi) / 2
        if sum(v ** k for v in inv) > 1:
            lo = k
        else:
            hi = k
    return [v ** k for v in inv]


def norm_shin(odds):
    pi = [1 / o for o in odds]
    b = sum(pi)

    def probs(z):
        return [(math.sqrt(z * z + 4 * (1 - z) * p * p / b) - z) / (2 * (1 - z)) for p in pi]

    lo, hi = 0.0, 0.5
    for _ in range(200):
        z = (lo + hi) / 2
        if sum(probs(z)) > 1:
            lo = z
        else:
            hi = z
    p = probs(z)
    s = sum(p)
    return [v / s for v in p]


def vovoteca_rounded(g):
    return [g[5] / 100, g[6] / 100, g[7] / 100]


def boost_draw(p, delta):
    q = [p[0], p[1] * delta, p[2]]
    s = sum(q)
    return [v / s for v in q]


def shrink(p, w, base=(0.45, 0.26, 0.29)):
    return [(1 - w) * a + w * b for a, b in zip(p, base)]


SCENARIOS = {
    "S0 proporcional arredondado (usado antes)": lambda g: vovoteca_rounded(g),
    "S1 proporcional sem arredondar": lambda g: norm_proportional(g[2:5]),
    "S2 potencia": lambda g: norm_power(g[2:5]),
    "S3 Shin": lambda g: norm_shin(g[2:5]),
    "S4 Shin + empate x1,15": lambda g: boost_draw(norm_shin(g[2:5]), 1.15),
    "S5 Shin + empate x1,30": lambda g: boost_draw(norm_shin(g[2:5]), 1.30),
    "S6 Shin encolhido 20% p/ taxa-base 45/26/29 (premissa)": lambda g: shrink(norm_shin(g[2:5]), 0.20),
}


def build_probs(fn):
    return {g[0]: fn(g) for g in GAMES}


# ---------------------------------------------------------------------------
# Estruturas
# ---------------------------------------------------------------------------
def cover_top(p, k):
    """indices dos k resultados mais provaveis"""
    return sorted(range(3), key=lambda i: -p[i])[:k]


def metrics(cov_sets, probs):
    """cov_sets: {jogo: [indices cobertos]}"""
    c = {i: sum(probs[i][j] for j in s) for i, s in cov_sets.items()}
    k = {i: len(s) for i, s in cov_sets.items()}
    p14 = math.prod(c.values())
    sum_q_over_c = sum((1 - c[i]) / c[i] for i in c)
    p13 = p14 * (1 + sum_q_over_c)
    e13 = p14 * (sum(k[i] - 1 for i in k) + sum(k[i] * (1 - c[i]) / c[i] for i in c))
    combos = math.prod(k.values())
    return {"p14": p14, "p13": p13, "e13": e13, "combos": combos, "cost": combos * PRICE_PER_COMBO}


def enumerate_structs(probs, t, d, key="p14", top=3):
    ids = [g[0] for g in GAMES]
    res = []
    for T in itertools.combinations(ids, t):
        rest = [i for i in ids if i not in T]
        for D in itertools.combinations(rest, d):
            cov = {}
            for i in ids:
                if i in T:
                    cov[i] = [0, 1, 2]
                elif i in D:
                    cov[i] = cover_top(probs[i], 2)
                else:
                    cov[i] = cover_top(probs[i], 1)
            m = metrics(cov, probs)
            res.append((m[key], T, D, cov, m))
    res.sort(key=lambda r: -r[0])
    return res[:top]


def fmt_cov(cov):
    return " ".join(f"{i}:{''.join(OUT[j] for j in sorted(s))}" for i, s in cov.items() if len(s) > 1) + \
           " | secos " + " ".join(f"{i}:{OUT[s[0]]}" for i, s in cov.items() if len(s) == 1)


def one_in(x):
    return f"1 em {1 / x:,.0f}".replace(",", ".")


def main():
    # cenario-base daqui em diante: Shin aplicado as odds brutas (escolha de modelagem, nao validada)
    base = build_probs(SCENARIOS["S3 Shin"])
    print("Cenario-base das secoes 1, 5-10: S3 Shin (odds brutas, margem removida pelo metodo de Shin)")
    print("=" * 78)
    print("1) MARGEM DA CASA E METODOS DE NORMALIZACAO (por jogo)")
    print("=" * 78)
    print("jogo | overround | prop(1/X/2) | potencia | Shin | Vovoteca")
    for g in GAMES:
        o = g[2:5]
        over = sum(1 / x for x in o) - 1
        pp, pw, sh = norm_proportional(o), norm_power(o), norm_shin(o)
        f = lambda p: "/".join(f"{100 * v:4.1f}" for v in p)
        print(f"{g[0]:>2} {g[1][:26]:<26} {100 * over:4.1f}% | {f(pp)} | {f(pw)} | {f(sh)} | {g[5]}/{g[6]}/{g[7]}")
    ov = [sum(1 / x for x in g[2:5]) - 1 for g in GAMES]
    print(f"overround medio: {100 * sum(ov) / len(ov):.1f}%  (min {100 * min(ov):.1f}%, max {100 * max(ov):.1f}%)")
    exp_x = sum(v[1] for v in base.values())
    print(f"empates esperados pelo modelo (Shin): {exp_x:.2f} de 14")

    print()
    print("=" * 78)
    print("2) COMPARACAO COM APOSTA ALEATORIA (checagem de aritmetica)")
    print("=" * 78)
    print(f"3^14 = {TOTAL_COMBOS:,}".replace(",", "."))
    for n in (2, 192, 243, 864):
        print(f"{n:>4} combinacoes aleatorias: {one_in(n / TOTAL_COMBOS)}  (independe das odds)")

    print()
    print("=" * 78)
    print("3) OPCOES A e B - otimizacao exaustiva por cenario")
    print("=" * 78)
    for name, fn in SCENARIOS.items():
        probs = build_probs(fn)
        a = enumerate_structs(probs, 1, 6)[0]
        b = enumerate_structs(probs, 5, 0)[0]
        print(f"\n{name}")
        for lab, r in (("A 6d+1t", a), ("B 5t   ", b)):
            m = r[4]
            print(f"  {lab}: P14 {one_in(m['p14'])} ({100 * m['p14']:.3f}%) | P>=13 {100 * m['p13']:.2f}% "
                  f"| E[#13] {m['e13']:.3f} | R$ {m['cost']:.0f} | triplos {r[1]} duplos {r[2]}")

    print()
    print("=" * 78)
    print("4) VOLANTES PROPOSTOS ANTES, AVALIADOS SOB CADA CENARIO")
    print("=" * 78)
    ticket_a = {1: [0, 2], 2: [0], 3: [0], 4: [0, 1, 2], 5: [0], 6: [0, 2], 7: [2], 8: [0],
                9: [0, 2], 10: [0, 1], 11: [0, 2], 12: [0], 13: [0, 2], 14: [0]}
    ticket_b = {1: [0, 1, 2], 2: [0], 3: [0], 4: [0, 1, 2], 5: [0], 6: [0, 1, 2], 7: [2], 8: [0],
                9: [2], 10: [0], 11: [0, 1, 2], 12: [0], 13: [0, 1, 2], 14: [0]}
    # variante de A que cobre empate nos duplos 1,9,13 em vez de 1/2 (1X, X2, 1X...)
    ticket_a_x = dict(ticket_a)
    ticket_a_x.update({1: [1, 2], 9: [1, 2], 13: [0, 1]})
    for name, fn in SCENARIOS.items():
        probs = build_probs(fn)
        row = []
        for lab, t in (("A", ticket_a), ("B", ticket_b), ("A c/ empates em 1,9,13", ticket_a_x)):
            m = metrics(t, probs)
            row.append(f"{lab}: {100 * m['p14']:.3f}% / >=13 {100 * m['p13']:.1f}%")
        print(f"{name[:44]:<44} " + " | ".join(row))

    print()
    print("=" * 78)
    print("5) FRONTEIRA CUSTO x PROBABILIDADE (cenario Shin, ate ~R$ 580)")
    print("=" * 78)
    configs = [(0, 7), (3, 2), (4, 1), (2, 4), (1, 6), (3, 3), (5, 0), (0, 8), (2, 5)]
    configs.sort(key=lambda c: 3 ** c[0] * 2 ** c[1])
    for t, d in configs:
        r = enumerate_structs(base, t, d)[0]
        m = r[4]
        print(f"{t}t+{d}d  combos {m['combos']:>3}  R$ {m['cost']:>4.0f}  P14 {one_in(m['p14']):<14} "
              f"P>=13 {100 * m['p13']:5.2f}%  P14/R$ {1e5 * m['p14'] / m['cost']:.2f} por 100 mil  "
              f"triplos {r[1]} duplos {r[2]}")

    print()
    print("=" * 78)
    print("6) AUDITORIA DA OTIMIZACAO vs HEURISTICA SIMPLES (cobrir os jogos mais equilibrados)")
    print("=" * 78)
    flat = sorted(base, key=lambda i: max(base[i]))  # mais equilibrados primeiro
    cov = {}
    for pos, i in enumerate(flat):
        cov[i] = [0, 1, 2] if pos < 1 else cover_top(base[i], 2) if pos < 7 else cover_top(base[i], 1)
    m = metrics(cov, base)
    opt = enumerate_structs(base, 1, 6)[0][4]
    print(f"heuristica (1 triplo + 6 duplos nos 7 mais equilibrados): P14 {one_in(m['p14'])} | otimo exaustivo: {one_in(opt['p14'])}")
    secos_only = metrics({i: cover_top(base[i], 1) for i in base}, base)
    print(f"14 secos nos favoritos: {one_in(secos_only['p14'])}  (custo R$ 2,00)")

    print()
    print("=" * 78)
    print("7) CUSTO DE OPORTUNIDADE DE CADA DUPLO (par escolhido vs alternativas)")
    print("=" * 78)
    for g in GAMES:
        p = base[g[0]]
        pairs = {"1X": p[0] + p[1], "12": p[0] + p[2], "X2": p[1] + p[2]}
        best = max(pairs, key=pairs.get)
        print(f"{g[0]:>2} {g[1][:26]:<26} " + "  ".join(f"{k} {100 * v:4.1f}%" for k, v in pairs.items())
              + f"   melhor={best}")

    print()
    print("=" * 78)
    print("8) DRAW EXPOSURE - 5 duplos sem empate (1,6,9,11,13)")
    print("=" * 78)
    for name in ("S3 Shin", "S4 Shin + empate x1,15", "S5 Shin + empate x1,30"):
        probs = build_probs(SCENARIOS[name])
        pnx = math.prod(1 - probs[i][1] for i in (1, 6, 9, 11, 13))
        print(f"{name[:44]:<44} P(nenhum empate nesses 5) = {100 * pnx:.1f}%  -> pelo menos 1 empate = {100 * (1 - pnx):.1f}%")

    print()
    print("=" * 78)
    print("9) PONTO DE EQUILIBRIO - checagem (necessario, nao suficiente)")
    print("=" * 78)
    for lab, t in (("A", ticket_a), ("B", ticket_b)):
        m = metrics(t, base)
        print(f"{lab}: custo R$ {m['cost']:.0f} / P14 {100 * m['p14']:.3f}% = premio por ganhador de R$ {m['cost'] / m['p14']:,.0f} "
              f"(so 14 acertos; ignora rateio e premio de 13)".replace(",", "."))
        for prize13 in (2000, 7000, 13000):
            rev13 = m["e13"] * prize13
            need14 = max(0.0, m["cost"] - rev13) / m["p14"]
            print(f"   premio por aposta de 13 = R$ {prize13:>6,}: retorno esperado 13 = R$ {rev13:6.0f} "
                  f"-> 14 precisaria pagar R$ {need14:,.0f} por ganhador".replace(",", "."))

    print()
    print("=" * 78)
    print("10) OBSERVADO (materias de imprensa; NAO validado na Caixa)")
    print("=" * 78)
    obs = [
        # concurso, ganhadores 14, apostas 13, premio por aposta 13, arrecadacao (se informada)
        (1250, 0, 5, 22066.86, None),
        (1261, 0, 3, 25102.41, None),
        (1262, 3, 53, 1809.08, None),
        (1263, 0, 4, 13692.61, None),
        (1268, 0, 47, 2131.76, 1821690.0),
    ]
    for c, w14, n13, pr13, arr in obs:
        pool13 = n13 * pr13
        s_inf = pool13 / 0.055
        extra = f" | arrecadacao informada R$ {arr:,.0f}: 5,5% = R$ {0.055 * arr:,.0f}".replace(",", ".") if arr else ""
        print(f"concurso {c}: 14 acertos={w14}  13 acertos={n13} x R$ {pr13:,.2f} => pool13 R$ {pool13:,.0f} "
              f"=> arrecadacao inferida R$ {s_inf:,.0f}{extra}".replace(",", "."))
    draws = [(1250, 5), (1261, 5), (1263, 4), (1268, 3)]
    nd = sum(d for _, d in draws)
    print(f"empates observados nesses 4 concursos: {nd}/56 = {100 * nd / 56:.1f}% "
          f"(modelo 1275: {100 * exp_x / 14:.1f}%; erro-padrao amostral ~ {100 * math.sqrt(0.26 * 0.74 / 56):.1f} p.p.)")

    # esperado de acertadores de 14 se a multidao apostasse "como o mercado"
    coll = math.prod(sum(p * p for p in base[i]) for i in base)
    print(f"\nteste de sanidade: se cada combinacao fosse sorteada pela distribuicao do mercado, "
          f"P(combinacao = resultado) = {coll:.2e}; com ~900 mil combinacoes => ~{0.9e6 * coll:.1f} acertadores de 14 esperados "
          f"(observado nos 5 concursos acima: media 0,6 - amostra pequena e concursos diferentes)")


if __name__ == "__main__":
    main()
