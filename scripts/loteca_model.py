"""
Modelo da Loteca — biblioteca reutilizável (reconstrução da metodologia v2).

Conteúdo:
  1. Remoção de margem das odds: Shin (base), proporcional e potência.
  2. Ajustes por notícia (AJ) em pontos percentuais, com motivo registrado.
  3. Cenários de sensibilidade (base, Shin puro, proporcional, potência,
     empate x1,15, encolhido 20% para as taxas-base 45/26/29).
  4. Otimizador: enumera todas as formas de distribuir D duplos e T triplos
     pelos 14 jogos e escolhe por MAXIMIN entre cenários (desempate: P(14)).
  5. Métricas de cartão: P(14), P(13 exato), P(>=13), E[#combinações com 13].
  6. Avaliação pós-concurso: log loss e Brier.

Premissa declarada: os 14 jogos são independentes.
Nada aqui é promessa de ganho: são estimativas com premissas.

Uso: um script por concurso (ex.: loteca_1281.py) importa este módulo,
define JOGOS, ODDS, AJ e chama `relatorio(...)`.
"""

from __future__ import annotations

import itertools
import math
from dataclasses import dataclass

RES = ("1", "X", "2")
TAXAS_BASE = (0.45, 0.26, 0.29)  # mandante / empate / visitante (referência do projeto)
GAP_PAR_MOEDA = 0.02  # 2 p.p.: abaixo disso o 2º e o 3º são "moeda"


# ---------------------------------------------------------------------------
# 1. Remoção de margem
# ---------------------------------------------------------------------------

def _bisect(f, lo, hi, it=200):
    """Raiz de f em [lo, hi] por bisseção (f(lo) e f(hi) com sinais opostos)."""
    flo = f(lo)
    for _ in range(it):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def proporcional(odds):
    """Divide cada probabilidade implícita pelo overround."""
    inv = [1 / o for o in odds]
    s = sum(inv)
    return [x / s for x in inv]


def potencia(odds):
    """p_i = (1/o_i)^k, com k tal que a soma seja 1 (corrige viés favorito-azarão)."""
    inv = [1 / o for o in odds]
    k = _bisect(lambda k: sum(x ** k for x in inv) - 1, 0.05, 20.0)
    p = [x ** k for x in inv]
    s = sum(p)
    return [x / s for x in p]


def shin(odds):
    """
    Método de Shin (1993): modela a margem como proteção contra apostadores
    com informação privilegiada (fração z). Resolve z para que soma(p) = 1.
    """
    inv = [1 / o for o in odds]
    b = sum(inv)
    if b <= 1:  # sem margem (ou odds de exchange): nada a remover
        return [x / b for x in inv]

    def ps(z):
        return [(math.sqrt(z * z + 4 * (1 - z) * x * x / b) - z) / (2 * (1 - z)) for x in inv]

    z = _bisect(lambda z: sum(ps(z)) - 1, 0.0, 0.4)
    p = ps(z)
    s = sum(p)
    return [x / s for x in p]


METODOS = {"shin": shin, "proporcional": proporcional, "potencia": potencia}


# ---------------------------------------------------------------------------
# 2. Ajustes e cenários
# ---------------------------------------------------------------------------

def aplicar_aj(p, aj):
    """aj = (d1, dX, d2) em p.p. (soma 0). Recorta em 1% e renormaliza."""
    if not aj:
        return list(p)
    q = [max(0.01, pi + d / 100) for pi, d in zip(p, aj)]
    s = sum(q)
    return [x / s for x in q]


def empate_x(p, fator=1.15):
    q = [p[0], p[1] * fator, p[2]]
    s = sum(q)
    return [x / s for x in q]


def encolher(p, alvo=TAXAS_BASE, w=0.20):
    return [(1 - w) * a + w * b for a, b in zip(p, alvo)]


def cenarios(odds_por_jogo, aj_por_jogo):
    """Devolve {nome_cenario: [[p1,pX,p2] x 14]}."""
    base = [aplicar_aj(shin(o), aj_por_jogo.get(i)) for i, o in enumerate(odds_por_jogo, 1)]
    return {
        "base (Shin+AJ)": base,
        "Shin puro": [shin(o) for o in odds_por_jogo],
        "proporcional+AJ": [aplicar_aj(proporcional(o), aj_por_jogo.get(i))
                            for i, o in enumerate(odds_por_jogo, 1)],
        "potencia+AJ": [aplicar_aj(potencia(o), aj_por_jogo.get(i))
                        for i, o in enumerate(odds_por_jogo, 1)],
        "empate x1,15": [empate_x(p) for p in base],
        "encolhido 20%": [encolher(p) for p in base],
    }


# ---------------------------------------------------------------------------
# 3. Cobertura por jogo (seco / duplo / triplo)
# ---------------------------------------------------------------------------

def ordem(p):
    """Índices dos resultados do mais ao menos provável."""
    return sorted(range(3), key=lambda k: -p[k])


def par_moeda(p):
    """True se 2º e 3º mais prováveis estão a menos de 2 p.p. (regra do par)."""
    o = ordem(p)
    return abs(p[o[1]] - p[o[2]]) < GAP_PAR_MOEDA


def cobertura(p, tipo, par_override=None):
    """
    Resultados marcados no jogo.
      tipo: 'S' (seco), 'D' (duplo), 'T' (triplo)
      par_override: para duplo, string como '1X', 'X2', '12' decidida por
      evidência ou contra a multidão quando o par é 'moeda'.
    """
    o = ordem(p)
    if tipo == "T":
        return (0, 1, 2)
    if tipo == "D":
        if par_override:
            return tuple(sorted(RES.index(c) for c in par_override))
        return tuple(sorted(o[:2]))
    return (o[0],)


def rotulo(cob):
    return "".join(RES[k] for k in cob)


# ---------------------------------------------------------------------------
# 4. Métricas do cartão
# ---------------------------------------------------------------------------

def metricas_cartao(probs, coberturas):
    """
    probs: [[p1,pX,p2] x 14]; coberturas: [tupla de índices x 14]
    Devolve P(14), P(13 exato), P(>=13) e E[#combinações com 13 acertos].
    """
    c = [sum(p[k] for k in cob) for p, cob in zip(probs, coberturas)]
    n = [len(cob) for cob in coberturas]
    p14 = math.prod(c)
    p13 = sum((1 - c[i]) * math.prod(c[j] for j in range(len(c)) if j != i) for i in range(len(c)))
    # Regras da Caixa ("Quantidade de prêmios a receber"):
    #  - acertando 14: cada jogo com k colunas gera (k-1) combinações de 13
    #    (1 por duplo, 2 por triplo);
    #  - errando exatamente 1 jogo com k colunas marcadas (todas erradas):
    #    k combinações de 13 (seco errado = 1; duplo errado = 2).
    e13 = p14 * sum(k - 1 for k in n) + sum(
        n[i] * (1 - c[i]) * math.prod(c[j] for j in range(len(c)) if j != i) for i in range(len(c)))
    return {"P14": p14, "P13": p13, "P>=13": p14 + p13, "E13": e13, "cov": c}


def combinacoes(estrutura):
    return math.prod(len(c) for c in estrutura)


# Máximo de duplos permitido para cada nº de triplos (tabela de preços da Caixa,
# copiada pelo usuário em 05/11/2026). Ex.: 3 triplos -> até 5 duplos (864 apostas).
MAX_DUPLOS_POR_TRIPLOS = {0: 9, 1: 8, 2: 6, 3: 5, 4: 3, 5: 1, 6: 0}


def estrutura_valida(n_duplos, n_triplos):
    return n_triplos in MAX_DUPLOS_POR_TRIPLOS and n_duplos <= MAX_DUPLOS_POR_TRIPLOS[n_triplos] \
        and n_duplos + n_triplos >= 1


# ---------------------------------------------------------------------------
# 5. Otimizador (maximin entre cenários)
# ---------------------------------------------------------------------------

@dataclass
class Resultado:
    tipos: list          # 'S'/'D'/'T' por jogo
    p14_por_cenario: dict
    pior: float
    base: float


def otimizar(cens, n_duplos, n_triplos, par_override=None, top=5, cenario_base="base (Shin+AJ)"):
    """
    Enumera todas as distribuições de D duplos e T triplos nos 14 jogos.
    Critério: maximizar o pior P(14) entre os cenários; desempate pelo P(14) base.
    O par do duplo é definido pelo cenário base (ou pelo par_override).
    """
    if not estrutura_valida(n_duplos, n_triplos):
        raise ValueError(f"{n_duplos}D + {n_triplos}T não existe na tabela de preços da Caixa")
    par_override = par_override or {}
    base = cens[cenario_base]
    n = len(base)
    res = []
    for tri in itertools.combinations(range(n), n_triplos):
        resto = [i for i in range(n) if i not in tri]
        for dup in itertools.combinations(resto, n_duplos):
            tipos = ["S"] * n
            for i in tri:
                tipos[i] = "T"
            for i in dup:
                tipos[i] = "D"
            covs = [cobertura(base[i], tipos[i], par_override.get(i + 1)) for i in range(n)]
            pc = {nome: math.prod(sum(p[k] for k in cv) for p, cv in zip(ps, covs))
                  for nome, ps in cens.items()}
            res.append(Resultado(tipos, pc, min(pc.values()), pc[cenario_base]))
    res.sort(key=lambda r: (-r.pior, -r.base))
    return res[:top]


# ---------------------------------------------------------------------------
# 6. Avaliação pós-concurso
# ---------------------------------------------------------------------------

def log_loss(probs, resultados):
    """Média de -ln(p do resultado ocorrido). resultados: lista de '1','X','2'."""
    return -sum(math.log(p[RES.index(r)]) for p, r in zip(probs, resultados)) / len(resultados)


def brier(probs, resultados):
    """Brier multiclasse médio (0 = perfeito, 2 = pior)."""
    tot = 0.0
    for p, r in zip(probs, resultados):
        y = [1.0 if RES[k] == r else 0.0 for k in range(3)]
        tot += sum((pk - yk) ** 2 for pk, yk in zip(p, y))
    return tot / len(resultados)


# ---------------------------------------------------------------------------
# 7. Saída
# ---------------------------------------------------------------------------

ESTRATEGIAS = {
    "A": {"duplos": 6, "triplos": 0, "desc": "6 duplos (64 comb., R$ 128)"},
    "B": {"duplos": 0, "triplos": 5, "desc": "5 triplos (243 comb., R$ 486)"},
    "C": {"duplos": 4, "triplos": 2, "desc": "2 triplos + 4 duplos (144 comb., R$ 288) — referência antiga; hoje vale qualquer estrutura até R$ 600"},
}
PRECO = 2.00


def classificar(p):
    o = ordem(p)
    p1, p2 = p[o[0]], p[o[1]]
    if p1 >= 0.60:
        return "favorito forte"
    if p1 >= 0.48:
        return "favorito vulnerável" if p2 >= 0.25 else "favorito forte"
    if p1 - p2 < 0.05:
        return "alta incerteza" if p[o[2]] >= 0.25 else "jogo equilibrado"
    return "jogo equilibrado"


def pct(x, d=1):
    return f"{100 * x:5.{d}f}%"


def relatorio(jogos, odds, aj, motivos_aj=None, par_override=None, estrategias=("A", "B", "C"), cens=None):
    motivos_aj = motivos_aj or {}
    cens = cens or cenarios(odds, aj)
    base = cens["base (Shin+AJ)"]

    print("=" * 96)
    print("PROBABILIDADES (cenário base = Shin + ajustes)")
    print("=" * 96)
    print(f"{'#':>2}  {'Jogo':<34} {'Odds ref. 1/X/2':<20} {'p1':>6} {'pX':>6} {'p2':>6}  classificação / alertas")
    for i, (j, o, p) in enumerate(zip(jogos, odds, base), 1):
        al = []
        if par_moeda(p):
            al.append("PAR-MOEDA")
        if aj.get(i):
            al.append(f"AJ {aj[i]}")
        o_txt = "/".join(f"{x:.2f}" for x in o)
        print(f"{i:>2}  {j:<34} {o_txt:<20} {pct(p[0])} {pct(p[1])} {pct(p[2])}  {classificar(p)}"
              + (f"  [{'; '.join(al)}]" if al else ""))
    over = [sum(1 / x for x in o) - 1 for o in odds]
    print(f"\nMargem média das odds de referência (1 fonte por jogo; a base usa a média das fontes): {100 * sum(over) / len(over):.1f}%")
    if motivos_aj:
        print("\nAjustes registrados:")
        for k, v in motivos_aj.items():
            print(f"  jogo {k}: {aj.get(k)} p.p. — {v}")

    print("\nSensibilidade (p do favorito do cenário base, por cenário):")
    nomes = list(cens)
    print("  #  " + " ".join(f"{n[:14]:>15}" for n in nomes))
    for i in range(len(jogos)):
        f = ordem(base[i])[0]
        print(f" {i + 1:>2}  " + " ".join(f"{RES[f]}={pct(cens[n][i][f]):>9}" for n in nomes))

    saidas = {}
    for e in estrategias:
        cfg = ESTRATEGIAS[e]
        top = otimizar(cens, cfg["duplos"], cfg["triplos"], par_override)
        best = top[0]
        covs = [cobertura(base[i], best.tipos[i], (par_override or {}).get(i + 1)) for i in range(len(jogos))]
        m = metricas_cartao(base, covs)
        comb = combinacoes(covs)
        print("\n" + "=" * 96)
        print(f"ESTRATÉGIA {e}: {cfg['desc']}")
        print("=" * 96)
        for i, (j, cv) in enumerate(zip(jogos, covs), 1):
            print(f"{i:>2}  {j:<34} {rotulo(cv):<4} cobre {pct(m['cov'][i - 1])}")
        print(f"\nCombinações: {comb}  |  custo: R$ {comb * PRECO:.2f}")
        print(f"P(14) base: {pct(m['P14'], 3)}  (1 em {1 / m['P14']:,.0f})  |  P(13 exato): {pct(m['P13'])}"
              f"  |  P(>=13): {pct(m['P>=13'])}  |  E[#13]: {m['E13']:.3f}")
        print(f"P(14) por real: {m['P14'] / (comb * PRECO) * 1e4:.3f} por 10 mil")
        print("P(14) por cenário: " + " | ".join(f"{k}: {pct(v, 3)}" for k, v in best.p14_por_cenario.items()))
        print(f"Pior cenário (maximin): {pct(best.pior, 3)}")
        print("Alternativas próximas (top 5 por maximin):")
        for r in top:
            mult = [f"{i + 1}{t}" for i, t in enumerate(r.tipos) if t != "S"]
            print(f"   pior {pct(r.pior, 3)} | base {pct(r.base, 3)} | {' '.join(mult)}")
        saidas[e] = {"tipos": best.tipos, "coberturas": covs, "metricas": m, "comb": comb}
    return cens, saidas


# ---------------------------------------------------------------------------
# 8. Previsão de rateio pela multidão (método reconstruído da "VovoPrevisões")
# ---------------------------------------------------------------------------

def previsao_rateio(pct_multidao_no_resultado, combinacoes_totais):
    """
    Estima quantas apostas fizeram 14 e 13 a partir da enquete da multidão.
      pct_multidao_no_resultado: para cada jogo, a fração da multidão que marcou
        o resultado que ACONTECEU (ex.: VovoEnquete, 0.34 = 34%).
      combinacoes_totais: arrecadação / R$ 2,00.
    Premissa (forte): apostas independentes entre jogos. Na prática a multidão
    é correlacionada (quem crava favoritos crava todos), então é ordem de grandeza.
    Conferido no 1280: enquete (2.300 votos) + arrecadação ~R$ 1,5 mi
    -> E[14] = 0,17 (acumula) e E[13] = 8,4, batendo com "acumulado / 6 a 10" do Vovô.
    """
    # Piso de 0,1% evita divisão por zero quando a enquete não teve nenhum voto no resultado.
    w = [max(float(x), 0.001) for x in pct_multidao_no_resultado]
    p14 = math.prod(w)
    p13 = sum(p14 / w[i] * (1 - w[i]) for i in range(len(w)))
    return {"P14_aposta": p14, "P13_aposta": p13,
            "E14": combinacoes_totais * p14, "E13": combinacoes_totais * p13}


def multidao_em_fracao(multidao, n_jogos=14):
    """MULTIDAO de um loteca_<N>.py ({jogo: (p1, pX, p2)} em %) -> lista n x 3 em fração.
    Devolve None quando a enquete ainda não existe (o script grava ("", "", "") nos 14 jogos)
    ou está incompleta, em vez de quebrar com TypeError."""
    if not multidao:
        return None
    out = []
    for j in range(1, n_jogos + 1):
        v = multidao.get(j)
        if not v or any(not isinstance(x, (int, float)) for x in v):
            return None
        out.append([x / 100 for x in v])
    return out


# ---------------------------------------------------------------------------
# 9. Consenso entre fontes de mercado
# ---------------------------------------------------------------------------
# Cada fonte é {"nome", "hora", "tipo": "odds" | "prob", "dados": {jogo: (a, b, c)}}.
#   "odds": odds decimais → margem removida pelo método escolhido;
#   "prob": probabilidades já sem margem (ex.: Kalshi normalizado, em %).
# O consenso é a média simples das fontes disponíveis no jogo. A dispersão
# (máx − mín por resultado) mostra quanto as fontes discordam.

def probs_fonte(fonte, jogo, metodo="shin"):
    v = fonte["dados"].get(jogo)
    if not v:
        return None
    if fonte["tipo"] == "odds":
        return METODOS[metodo](list(v))
    s = sum(v)
    return [x / s for x in v]


def consenso(fontes, n_jogos=14, metodo="shin"):
    """Devolve [(média[3], dispersão[3], [(nome, p[3])...]) por jogo]."""
    out = []
    for j in range(1, n_jogos + 1):
        ps = [(f["nome"], probs_fonte(f, j, metodo)) for f in fontes]
        ps = [(nm, p) for nm, p in ps if p]
        if not ps:
            raise ValueError(f"jogo {j}: nenhuma fonte de mercado com dados")
        media = [sum(p[k] for _, p in ps) / len(ps) for k in range(3)]
        disp = [max(p[k] for _, p in ps) - min(p[k] for _, p in ps) for k in range(3)]
        out.append((media, disp, ps))
    return out


def cenarios_consenso(fontes, aj_por_jogo, n_jogos=14):
    """Mesmos cenários de `cenarios`, mas com a base = consenso das fontes."""
    por = {mt: [c[0] for c in consenso(fontes, n_jogos, mt)] for mt in METODOS}
    base = [aplicar_aj(p, aj_por_jogo.get(i)) for i, p in enumerate(por["shin"], 1)]
    return {
        "base (Shin+AJ)": base,
        "Shin puro": por["shin"],
        "proporcional+AJ": [aplicar_aj(p, aj_por_jogo.get(i)) for i, p in enumerate(por["proporcional"], 1)],
        "potencia+AJ": [aplicar_aj(p, aj_por_jogo.get(i)) for i, p in enumerate(por["potencia"], 1)],
        "empate x1,15": [empate_x(p) for p in base],
        "encolhido 20%": [encolher(p) for p in base],
    }



def comparar_fontes(fontes, n_jogos=14, metodo="shin", limite=0.03):
    """Cada fonte contra a média das OUTRAS (deixa ela de fora). Devolve
    [(jogo, fonte, diff[3])] só onde |diff| ≥ limite em algum resultado."""
    alertas = []
    for j in range(1, n_jogos + 1):
        ps = [(f["nome"], probs_fonte(f, j, metodo)) for f in fontes]
        ps = [(nm, p) for nm, p in ps if p]
        if len(ps) < 2:
            continue
        for nm, p in ps:
            outras = [q for n2, q in ps if n2 != nm]
            med = [sum(q[k] for q in outras) / len(outras) for k in range(3)]
            d = [p[k] - med[k] for k in range(3)]
            if max(abs(x) for x in d) >= limite:
                alertas.append((j, nm, d))
    return alertas


# ---------------------------------------------------------------------------
# 10. Prêmio esperado com rateio (otimizador econômico, versão 1)
# ---------------------------------------------------------------------------
# Auditoria de 06/11/2026: maximizar P(14) não é maximizar o prêmio esperado.
# Esta função estima E[prêmio] de um cartão por Monte Carlo sobre os resultados.
#
# Regras da Caixa usadas (regulamento colado pelo João, 05/11/2026):
#   fundo 14 = 55% × 70% × arrecadação (+ acumulado da 1ª faixa, se houver)
#   fundo 13 = 55% × 10% × arrecadação
#   CONCURSO REGULAR: se ninguém fizer 14, o fundo 14 ACUMULA (histórico 1000–1279:
#   em 152 de 153 concursos sem 14, os de 13 levaram só o fundo deles).
#   Só em concurso de distribuição obrigatória (ex.: 1265, final 5) os de 13 levam o fundo 14
#   → parâmetro `distribui_sem_14`.
#   IR: rateio publicado sai líquido de 30% quando o prêmio individual passa da isenção
#   (~R$ 2.259,20; histórico: 14 paga 27,0% de R com J = 0 = 0,7 × 38,5%). Verificar a lei vigente.
#   Prêmios por combinação (quantas "apostas simples" do cartão acertam 13/14):
#   acertando 14, cada duplo gera 1 combinação de 13 e cada triplo 2;
#   errando exatamente 1 jogo, gera 1 se o erro foi num seco e 2 se num duplo.
#
# Concorrentes: M = arrecadação / R$ 2 apostas simples, escolhendo cada coluna
# com as frequências da enquete (q), INDEPENDENTES entre jogos. Simplificação
# forte: bolões e desdobramentos criam correlação que este modelo ignora.
# W14 ~ Poisson(M·Q14(y)) e W13 ~ Poisson(M·Q13(y)), em que
# Q14(y) = Π q_i(y_i) e Q13(y) = Q14(y)·Σ (1 − q_i(y_i)) / q_i(y_i).

def premio_esperado(probs, multidao, coberturas, arrecadacao, acumulado14=0.0,
                    n_sims=200_000, seed=1, preco=PRECO, distribui_sem_14=False,
                    ir=0.30, isencao_ir=2259.20):
    import numpy as np

    rng = np.random.default_rng(seed)
    P = np.array(probs, float)
    Q = np.clip(np.array(multidao, float), 1e-4, None)
    Q = Q / Q.sum(axis=1, keepdims=True)
    n = len(P)
    cum = P.cumsum(axis=1)
    u = rng.random((n_sims, n))
    Y = (u[:, :, None] > cum[None, :, :]).sum(axis=2)          # resultado sorteado (0,1,2) por jogo
    Y = np.minimum(Y, 2)

    cov = np.zeros((n, 3), bool)
    k = np.array([len(c) for c in coberturas])
    for i, c in enumerate(coberturas):
        cov[i, list(c)] = True
    acerta = cov[np.arange(n)[None, :], Y]                       # (sims, n)
    erros = (~acerta).sum(axis=1)
    c14 = (erros == 0).astype(float)
    c13 = np.where(erros == 0, (k - 1).sum(), 0.0)
    um = erros == 1
    if um.any():
        j_err = np.argmax(~acerta[um], axis=1)
        c13[um] = k[j_err]

    M = arrecadacao / preco
    qy = Q[np.arange(n)[None, :], Y]                              # fração da multidão no resultado
    Q14 = np.exp(np.log(qy).sum(axis=1))
    Q13 = Q14 * ((1 - qy) / qy).sum(axis=1)
    lam14, lam13 = M * Q14, M * Q13
    # IR de 30% só sobre o fundo NOVO: o acumulado já entra líquido (1288: +30,8% = 0,7 × 38,5% + 0,7 × 5,5%)
    f14 = 0.55 * 0.70 * arrecadacao * (1 - ir) + acumulado14
    f13 = 0.55 * 0.10 * arrecadacao

    # 14: dividimos o fundo com W14 ~ Poisson(lam14): E[1/(1+W)] = (1 - e^-λ)/λ
    e_inv = np.where(lam14 > 1e-9, -np.expm1(-lam14) / np.maximum(lam14, 1e-12), 1.0)
    g14 = c14 * f14 * e_inv
    # 13 (aproximação pela média): nossa fração = c13 / (c13 + λ13)
    frac13 = np.where(c13 > 0, c13 / (c13 + lam13), 0.0)
    g13 = f13 * frac13
    # Só em concurso de distribuição obrigatória: sem nenhum 14, os 13 levam o fundo 14
    g13_extra = np.where(c14 == 0, f14 * np.exp(-lam14) * frac13, 0.0) if distribui_sem_14 else 0.0
    # IR de 30% (aprox.): sobre o 14 sempre (prêmio grande); sobre o 13 quando o prêmio
    # por combinação (fundo / (c13 + λ13)) passa da isenção.
    por13 = np.where(c13 > 0, f13 / np.maximum(c13 + lam13, 1e-9), 0.0)
    g13 = np.where(por13 > isencao_ir, g13 * (1 - ir), g13)
    total = g14 + g13 + g13_extra
    custo = math.prod(len(c) for c in coberturas) * preco
    return {"E_premio": float(total.mean()), "custo": custo,
            "retorno_por_real": float(total.mean() / custo),
            "E_14": float(g14.mean()), "E_13": float((g13 + g13_extra).mean()),
            "P14": float(c14.mean())}
