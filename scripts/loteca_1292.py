"""
Loteca 1292 — terça 05/01 e quarta 06/01/2027 (prêmio estimado R$ 600 mil).

Grade e horários (BRT): imagem 1292-GRADE-2.png do Vovoteca, igual à página de programação da Caixa.
Prazo: terça 05/01/2027 às 15h (Caixa e Jornalheiros; o Vovoteca diz 15h30). CONFIRMAR NO APP.

Fontes de mercado: Kalshi (01/01 22h36 BRT, 14 jogos), Polymarket (01/01 ~22h40, só jogos com volume
>= US$ 200) e Bolsa Vovoteca (mercado europeu de 01/01; entra por decisão do João, não é independente).
Sem casas. Enquete não coletada (só aparece para quem vota, e não votamos).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

N = 1292

JOGOS = [
    "Lazio x Inter de Milão", "Nottingham Forest x Hull City", "Sunderland x Liverpool", "Arsenal x Brentford",
    "Brighton x Bournemouth", "Everton x Aston Villa", "Milan x Fiorentina", "Juventus x Torino",
    "Lecce x Parma", "Frosinone x Bologna", "Atalanta x Como", "Crystal Palace x Chelsea",
    "Fulham x Tottenham", "Leeds United x Manchester City",
]

COMP = {j: ("Serie A" if j in (1, 7, 8, 9, 10, 11) else "Premier League") for j in range(1, 15)}
QUANDO = {1: "qua 06/01 · 16h45", 2: "ter 05/01 · 16h30", 3: "ter 05/01 · 17h15", 4: "ter 05/01 · 16h30",
          5: "ter 05/01 · 16h30", 6: "ter 05/01 · 16h30", 7: "ter 05/01 · 16h45", 8: "qua 06/01 · 8h30",
          9: "qua 06/01 · 11h", 10: "qua 06/01 · 11h", 11: "qua 06/01 · 14h", 12: "qua 06/01 · 16h30",
          13: "qua 06/01 · 16h30", 14: "qua 06/01 · 17h15"}

# Bolsa Vovoteca 1292 (mercado europeu 01/01/2027), percentuais lidos na imagem 1292-BOLSA.png.
BOLSA = {1: (37, 25, 38), 2: (61, 23, 16), 3: (19, 22, 59), 4: (62, 21, 17), 5: (57, 22, 21), 6: (34, 27, 39),
         7: (55, 23, 22), 8: (65, 21, 14), 9: (47, 29, 24), 10: (40, 25, 35), 11: (30, 25, 45), 12: (22, 24, 54),
         13: (28, 27, 45), 14: (29, 25, 46)}

# Kalshi 01/01 22h36 BRT (ponto médio bid/ask, normalizado a 100).
KALSHI = {1: (36.3, 26.4, 37.3), 2: (60.6, 23.2, 16.3), 3: (18.4, 23.4, 58.2), 4: (63.2, 21.4, 15.4),
          5: (56.8, 22.6, 20.6), 6: (30.7, 26.6, 42.7), 7: (55.2, 23.4, 21.4), 8: (65.5, 21.0, 13.5),
          9: (47.5, 28.5, 24.0), 10: (41.0, 24.5, 34.5), 11: (30.7, 24.6, 44.7), 12: (21.4, 24.4, 54.2),
          13: (27.6, 26.6, 45.7), 14: (29.5, 26.0, 44.5)}

# Polymarket 01/01 (ponto médio). Volume somado das 3 pontas, em US$. Entra só com >= US$ 200.
POLY_VOL = {1: 1043, 2: 456, 3: 227, 4: 744, 5: 52, 6: 449, 7: 749, 8: 173, 9: 49, 10: 104, 11: 45, 12: 128, 13: 84,
            14: 3003}
_POLY = {1: (36.0, 25.5, 37.5), 2: (61.5, 23.5, 15.5), 3: (18.5, 23.5, 58.5), 4: (62.5, 21.5, 15.5),
         5: (56.5, 23.5, 20.5), 6: (31.0, 26.5, 43.0), 7: (55.5, 23.5, 21.5), 8: (65.5, 21.5, 13.5),
         9: (47.5, 28.5, 24.5), 10: (41.0, 24.5, 34.5), 11: (31.0, 24.5, 44.5), 12: (21.5, 23.5, 54.5),
         13: (27.5, 27.0, 46.0), 14: (29.5, 26.5, 44.5)}
POLY = {j: v for j, v in _POLY.items() if POLY_VOL[j] >= 200}

FONTES = [
    {"nome": "Bolsa Vovoteca", "hora": "01/01 (mercado europeu)", "tipo": "prob", "dados": BOLSA},
    {"nome": "Kalshi", "hora": "01/01 22h36 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "01/01 ~22h40 BRT", "tipo": "prob", "dados": POLY},
]

ODDS = [[round(100 / x, 3) for x in KALSHI[i]] for i in range(1, 15)]  # só para o banco; consenso vem de FONTES
AJ = {}          # ajuste por notícia: zero no cartão (decisão do João, 17/11)
MOTIVOS_AJ = {}
PAR = {}
ENQUETES = []
MULTIDAO = {j: ("", "", "") for j in range(1, 15)}


def cenarios():
    return m.cenarios_consenso(FONTES, AJ)


def checar_fontes():
    """Cada fonte contra a média das OUTRAS, nos 14 jogos (alerta se ≥ 3 p.p.)."""
    al = m.comparar_fontes(FONTES)
    print("\nCada fonte x média das outras (alerta se ≥ 3 p.p.):")
    if not al:
        print("  nenhuma fonte se afasta 3 p.p. ou mais das demais em nenhum jogo")
    for j, nm, d in al:
        print(f"  jogo {j:>2} · {nm}: " + " ".join(f"{m.RES[i]} {100 * d[i]:+5.1f}" for i in range(3)))
    return al


TAGS = {j: "" for j in range(1, 15)}
DATAS = {j: ("2027-01-05" if j in (2, 3, 4, 5, 6, 7) else "2027-01-06") for j in range(1, 15)}


if __name__ == "__main__":
    cens, saidas = m.relatorio(JOGOS, ODDS, AJ, MOTIVOS_AJ, PAR, cens=cenarios())
    print("\nFontes por jogo (Shin), média e dispersão (máx − mín):")
    for j, (med, disp, ps) in enumerate(m.consenso(FONTES), 1):
        alerta = "  <-- fontes discordam ≥ 3 p.p." if max(disp) >= 0.03 else ""
        print(f"  {j:>2} média {' / '.join(f'{100 * x:4.1f}' for x in med)} | dispersão "
              f"{' / '.join(f'{100 * x:3.1f}' for x in disp)} | n={len(ps)}{alerta}")
    checar_fontes()
    if "--registrar" in sys.argv:
        import banco  # noqa: E402
        base = cens["base (Shin+AJ)"]
        odds_justas = [[round(1 / x, 3) for x in p] for p in base]
        info = {i: {"data": DATAS[i], "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2027-01-01 (Kalshi 22h36, Polymarket ~22h40, Bolsa Vovoteca 01/01; ver FONTES)",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
