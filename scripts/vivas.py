"""
Quantas apostas ainda disputam o prêmio, à medida que saem os resultados
(no estilo das "VovoPrevisões" do Vovoteca).

Ideia: cada combinação apostada (arrecadação / R$ 2) marca, em cada jogo, um
resultado com a frequência da multidão (enquetes da Loteca). Depois de k jogos
com resultado conhecido, a fração de combinações ainda VIVAS (acertou tudo até
agora) é Π w_jogo(resultado). Para os jogos que faltam, sorteia os resultados
pelo mercado (Monte Carlo) e estima ganhadores de 14 e 13.

Premissas (fortes, declarar sempre):
  - apostas independentes entre jogos. A multidão é correlacionada (quem crava
    favoritos crava todos), por isso o modelo bruto SUBESTIMA ganhadores.
    No 1280 previu 0,17 ganhador de 14 e 8,4 de 13; saíram 1 e 54 (≈ ×6).
    A faixa "calibrada ×6" vem de UM concurso: é ordem de grandeza, não medida.
  - arrecadação estimada pelo prêmio estimado da Caixa (prêmio ≈ 26,95% de R,
    líquido) quando não houver o valor oficial.

Uso:
  python3 scripts/vivas.py 1281                                  # antes dos jogos
  python3 scripts/vivas.py 1281 --res 2:1,4:2,13:1               # jogo:resultado já saídos
  python3 scripts/vivas.py 1281 --res 2:1 --cartao 1:2,2:1X,4:1X2,... --arrecadacao 1.9e6
"""
from __future__ import annotations

import argparse
import importlib
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

R_ = "1X2"
CALIB = 6.0          # fator do 1280 (1 concurso!) para a correlação da multidão
FRAC_14 = 0.2695     # prêmio de 14 publicado ≈ 26,95% da arrecadação (líquido de IR)
FRAC_13 = 0.055      # 13 abaixo da isenção


def parse_pares(txt):
    out = {}
    for par in (txt or "").split(","):
        if par.strip():
            j, r = par.split(":")
            out[int(j)] = r.strip().upper()
    return out


def estimar(P, W, C, res, n_sims=200_000, seed=1, k=1.0):
    """P, W: arrays 14x3 (mercado, multidão). res: {jogo: '1'|'X'|'2'}. Devolve resumo."""
    vivo = 1.0
    for j, r in res.items():
        vivo *= max(W[j - 1][R_.index(r)], 0.001)
    falta = [i for i in range(14) if (i + 1) not in res]
    rng = np.random.default_rng(seed)
    u = rng.random((n_sims, len(falta)))
    cum = P[falta].cumsum(1)
    out = (u[:, :, None] > cum[None, :, :]).sum(2)
    w_f = np.maximum(W[falta][np.arange(len(falta)), out], 0.001)
    w_k = np.array([max(W[j - 1][R_.index(r)], 0.001) for j, r in res.items()])
    p14 = vivo * w_f.prod(1)
    # 13: errou exatamente 1 jogo (já saído ou por sair)
    p13 = p14 * (((1 - w_f) / w_f).sum(1) + ((1 - w_k) / w_k).sum())
    e14, e13 = k * C * p14, k * C * p13
    return {"vivas": C * vivo, "frac_vivas": vivo, "p_acumula": float(np.exp(-e14).mean()),
            "e14_med": float(np.median(e14)), "e14_p90": float(np.quantile(e14, .9)),
            "e13_med": float(np.median(e13)), "e13_p10": float(np.quantile(e13, .1)),
            "e13_p90": float(np.quantile(e13, .9))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("concurso", type=int)
    ap.add_argument("--res", default="", help="resultados já saídos: 2:1,4:X,...")
    ap.add_argument("--cartao", default="", help="seu cartão: 1:2,2:1X,4:1X2,... (opcional)")
    ap.add_argument("--arrecadacao", type=float, help="R$; padrão: prêmio estimado / 0,2695")
    ap.add_argument("--premio-estimado", type=float, default=500_000.0, help="Caixa (1281: R$ 500 mil)")
    a = ap.parse_args()
    L = importlib.import_module(f"loteca_{a.concurso}")
    P = np.array(L.cenarios()["base (Shin+AJ)"])
    W = m.multidao_em_fracao(getattr(L, "MULTIDAO", None))
    if W is None:
        sys.exit(f"Concurso {a.concurso}: enquete da multidão ausente ou incompleta em loteca_{a.concurso}.py (ENQUETES).")
    W = np.array(W)
    R = a.arrecadacao or a.premio_estimado / FRAC_14
    C = R / 2.0
    res = parse_pares(a.res)
    print(f"Concurso {a.concurso} · arrecadação usada R$ {R:,.0f} → {C:,.0f} combinações · multidão: {L.MULTIDAO_FONTE}")
    print(f"Resultados lançados: {', '.join(f'{j}:{r}' for j, r in sorted(res.items())) or 'nenhum'}\n")
    for k, rot in ((1.0, "bruto (independência)"), (CALIB, f"calibrado 1280 (×{CALIB:g}, 1 concurso)")):
        e = estimar(P, W, C, res, k=k)
        if k == 1.0:
            print(f"Combinações ainda vivas (acertaram tudo até agora): {e['vivas']:,.0f} ({100 * e['frac_vivas']:.3g}% do total; com correlação da multidão, mais)\n")
        print(f"[{rot}]")
        print(f"  ganhadores de 14: mediana {e['e14_med']:.2f} · p90 {e['e14_p90']:.1f} · chance de ACUMULAR {100 * e['p_acumula']:.0f}%")
        print(f"  ganhadores de 13: mediana {e['e13_med']:.0f} (faixa 80%: {e['e13_p10']:.0f} a {e['e13_p90']:.0f})")
        if e["e14_med"] > 0:
            print(f"  prêmio de 14 por ganhador se sair a mediana: ~R$ {FRAC_14 * R / max(e['e14_med'], 1):,.0f}")
        print()
    cart = parse_pares(a.cartao)
    if cart and len(cart) < 14:
        print(f"Seu cartão tem {len(cart)} de 14 jogos: informe os 14 para calcular a chance.")
    elif cart:
        mortos = [j for j, r in res.items() if j in cart and r not in cart[j]]
        p_resto = math.prod(sum(P[j - 1][R_.index(x)] for x in cart[j]) for j in cart if j not in res)
        print("Seu cartão: " + ("MORTO para 14 (errou o jogo " + ", ".join(map(str, mortos)) + ")" if mortos
                                else f"VIVO · chance de fechar os 14 a partir daqui: {100 * p_resto:.3g}%"))
    print("\nObs.: ordem de grandeza. O modelo bruto subestima; o calibrado usa um único concurso.")


if __name__ == "__main__":
    main()
