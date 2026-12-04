"""
Loteca 1287 FS (final de semana) — sábado 05/12 e domingo 06/12/2026.
Registros: de quinta 03/12 (8h30) até as 16h de sábado 05/12 (confirmar no app). Programação sujeita a alteração (Vovoteca).
Grade (Vovoteca, 02/12): 1 Grêmio x Palmeiras (Copa do Brasil, dom 16h, Mané Garrincha) · 2 Brentford x Man. City · 3 Barcelona x Celta ·
4 Genoa x Torino · 5 Osasuna x Elche · 6 Everton x Fulham · 7 Newcastle x Sunderland · 8 Lazio x Atalanta · 9 Athletic Bilbao x Real Madrid ·
10 Tottenham x Arsenal · 11 Juventus x Udinese · 12 Getafe x Valencia · 13 Milan x Parma · 14 Atlético de Madrid x Betis.
PRELIMINAR (02/12 23h42 BRT): Kalshi em 13 jogos; jogo 1 (final da Copa do Brasil) só com Polymarket de volume ~US$ 220, soma 116,5% (normalizado, INCONFIÁVEL).
Faltam: Bolsa Vovoteca, enquete, casas de apostas, notícias/escalações, prêmio estimado e regra do concurso (regular?). GRAVAR a previsão de
ganhadores e a arrecadação ANTES do prazo (protocolo v1, métrica 2). Premissa: jogos independentes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1287

JOGOS = [
    "Grêmio x Palmeiras", "Brentford x Manchester City", "Barcelona x Celta de Vigo", "Genoa x Torino",
    "Osasuna x Elche", "Everton x Fulham", "Newcastle x Sunderland", "Lazio x Atalanta",
    "Athletic Bilbao x Real Madrid", "Tottenham x Arsenal", "Juventus x Udinese", "Getafe x Valencia",
    "Milan x Parma", "Atlético de Madrid x Real Betis",
]

# Kalshi 25/11 12h04-12h06 (dados/odds/kalshi_2026-11-25_1204 e _1206_BRT.csv), meio do spread.
# Jogos brasileiros (3, 7, 8, 10, 11, 12, 13) com spread de 2,5 a 34 p.p.: preço pouco confiável.
# Kalshi 29/11 01h BRT (dados/odds/kalshi_2026-11-29_0100_BRT.csv), meio do spread.
KALSHI = {  # 04/12 13h04 BRT (jogo 1 sem mercado no Kalshi)
    2: (28.0, 23.5, 48.5),
    3: (84.9, 9.5, 5.5),
    4: (42.7, 30.7, 26.6),
    5: (48.5, 27.0, 24.5),
    6: (41.3, 28.4, 30.3),
    7: (54.7, 25.1, 20.2),
    8: (48.5, 24.5, 27.0),
    9: (16.6, 19.6, 63.8),
    10: (23.4, 27.4, 49.3),
    11: (67.8, 20.6, 11.6),
    12: (38.2, 33.2, 28.6),
    13: (79.9, 13.6, 6.5),
    14: (60.8, 20.6, 18.6),
}
# Polymarket 30/11 ~07h30 BRT (jogo 8 sem mercado). Brutos, soma ~101%: a normalização fica por conta do consenso.
POLY = {  # 04/12 ~13h10 BRT; normalizado quando a soma passa de 103%; jogo 1 com volume baixo
    1: (12.0, 28.5, 60.0),
    2: (27.5, 24.5, 48.5),
    3: (84.5, 9.5, 5.9),
    4: (42.5, 30.5, 26.5),
    5: (48.5, 27.5, 24.5),
    6: (41.5, 28.5, 30.5),
    7: (54.5, 25.5, 20.5),
    8: (48.5, 24.5, 26.5),
    10: (22.5, 27.5, 49.5),
    11: (67.5, 20.5, 12.5),
    12: (37.5, 33.5, 29.5),
    13: (80.5, 13.5, 6.5),
}

# Bolsa Vovoteca 1287 (mercado europeu 02/12; cotas médias). Entra na média por decisão do João (17/11); mesmo mercado, não independente.
BOLSA = {
    1: (14, 25, 61),
    2: (30, 24, 46),
    3: (88, 8, 4),
    4: (43, 31, 26),
    5: (46, 27, 27),
    6: (40, 29, 31),
    7: (53, 25, 22),
    8: (48, 25, 27),
    9: (19, 24, 57),
    10: (27, 28, 45),
    11: (68, 20, 12),
    12: (38, 32, 30),
    13: (81, 13, 6),
    14: (58, 22, 20),
}

ODDS = [[round(100 / x, 2) for x in (KALSHI.get(i) or POLY[i])] for i in range(1, 15)]  # só para o relatório; o consenso usa FONTES

FONTES = [
    {"nome": "Kalshi", "hora": "04/12 13h04 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "04/12 ~13h10 BRT", "tipo": "prob", "dados": POLY},
    {"nome": "Bolsa Vovoteca", "hora": "02/12 (mercado europeu)", "tipo": "prob", "dados": BOLSA},
]


def cenarios():
    """Cenários com base no CONSENSO das fontes."""
    return m.cenarios_consenso(FONTES, AJ)


# Ajustes por notícia: zero no cartão (protocolo v1).
AJ = {}
MOTIVOS_AJ = {}
PAR = {}

TAGS = {i: "" for i in range(1, 15)}
TAGS[1] = "final;so-90-minutos"

# Multidão: VovoEnquete 1285, 538 votos (print do João, 22/11).
ENQUETES = [
    {"nome": "VovoEnquete", "n": 692, "hora": "03/12 (print do João; parcial, cedo)", "dados": {
        1: (17.05, 19.51, 63.44),
        2: (18.93, 26.3, 54.77),
        3: (88.73, 8.38, 2.89),
        4: (40.61, 44.22, 15.17),
        5: (70.38, 23.27, 6.36),
        6: (67.05, 23.27, 9.68),
        7: (73.7, 20.81, 5.49),
        8: (64.45, 22.69, 12.86),
        9: (9.68, 13.44, 76.88),
        10: (17.2, 26.16, 56.65),
        11: (83.96, 11.99, 4.05),
        12: (33.96, 40.17, 25.87),
        13: (85.84, 10.98, 3.18),
        14: (79.77, 15.75, 4.48),
    }},
]

SOFASCORE = {"hora": "", "dados": {}}


def _multidao():
    # Trava: cada enquete precisa ter os 14 jogos e cada linha somar ~100%.
    for e in ENQUETES:
        faltam = sorted(set(range(1, 15)) - set(e["dados"]))
        assert not faltam, f"enquete {e['nome']} sem os jogos {faltam}"
        for j, v in e["dados"].items():
            assert abs(sum(v) - 100) < 0.6, f"enquete {e['nome']}, jogo {j}: soma {sum(v):.2f}"
    out = {}
    if not ENQUETES:
        return {j: ("", "", "") for j in range(1, 15)}
    for j in range(1, 15):
        tot = [0.0, 0.0, 0.0]; n = 0
        for e in ENQUETES:
            v = e["dados"].get(j)
            if not v:
                continue
            s = sum(v)
            for k in range(3):
                tot[k] += e["n"] * 100 * v[k] / s
            n += e["n"]
        out[j] = tuple(round(x / n, 1) for x in tot)
    return out


MULTIDAO = _multidao()
MULTIDAO_FONTE = " + ".join(f"{e['nome']} (n={e['n']}, {e['hora']})" for e in ENQUETES) + "; média ponderada pelos votos"

COMP = {1: "Copa do Brasil", 2: "Premier", 3: "LaLiga", 4: "Serie A", 5: "LaLiga", 6: "Premier", 7: "Premier", 8: "Serie A", 9: "LaLiga", 10: "Premier", 11: "Serie A", 12: "LaLiga", 13: "Serie A", 14: "LaLiga"}


def checar_fontes():
    """Cada fonte contra a média das OUTRAS, nos 14 jogos (alerta se ≥ 3 p.p.).
    Substitui a antiga checagem com o Kalshi, que era circular (o Kalshi já entra na média)."""
    al = m.comparar_fontes(FONTES)
    print("\nCada fonte x média das outras (alerta se ≥ 3 p.p.):")
    if not al:
        print("  nenhuma fonte se afasta 3 p.p. ou mais das demais em nenhum jogo")
    for j, nm, d in al:
        print(f"  jogo {j:>2} · {nm}: " + " ".join(f"{m.RES[i]} {100 * d[i]:+5.1f}" for i in range(3)))
    return al


if __name__ == "__main__":
    cens, saidas = m.relatorio(JOGOS, ODDS, AJ, MOTIVOS_AJ, PAR, cens=cenarios())
    print("\nFontes por jogo (Shin), média e dispersão (máx − mín):")
    for j, (med, disp, ps) in enumerate(m.consenso(FONTES), 1):
        alerta = "  <-- fontes discordam ≥ 3 p.p." if max(disp) >= 0.03 else ""
        print(f"  {j:>2} média {' / '.join(f'{100 * x:4.1f}' for x in med)} | dispersão {' / '.join(f'{100 * x:3.1f}' for x in disp)} | n={len(ps)}{alerta}")
    checar_fontes()
    if "--registrar" in sys.argv:
        base = cens["base (Shin+AJ)"]
        # No banco, odd* = odds JUSTAS do consenso (1/p), coerentes com mkt*/mod* (média das fontes).
        odds_justas = [[round(1 / x, 3) for x in p] for p in base]
        info = {i: {"data": "2026-12-05" if i in (2, 3) else "2026-12-06", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-12-02 23h42 BRT (Kalshi + Polymarket)",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
