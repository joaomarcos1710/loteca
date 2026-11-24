"""
Loteca 1285 (ESPECIAL) — sábado 28/11 e domingo 29/11/2026.
Prazo: sábado 28/11 (horário-limite a confirmar). Prêmio estimado R$ 1 milhão (EG News).
Sem ganhador de 14, a faixa principal vai para os 13.

PRELIMINAR (24/11): Kalshi (24/11 16h14, 13 jogos) + Bolsa Vovoteca (22/11, 14 jogos).
Refazer na manhã de sábado: checar escalação/rotação de todos os jogos e recoletar odds.
Premissa: jogos independentes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1285

JOGOS = [
    "Palmeiras x Estudiantes", "Real Madrid x Alavés", "Botafogo-RJ x Bahia", "Everton x Liverpool",
    "Celta x Villarreal", "Valencia x Osasuna", "Coritiba x Flamengo", "Vitória x Santos",
    "Arsenal x Manchester City", "Corinthians x Grêmio", "Mirassol x Athletico-PR", "Internacional x Bragantino",
    "Atlético-MG x Vasco", "Real Sociedad x Sevilla",
]

# Kalshi 24/11 16h12-16h14 (dados/odds/kalshi_2026-11-24_1612 e _1614_BRT.csv), meio do spread.
# Jogos brasileiros (3, 7, 8, 10, 11, 12, 13) com spread de 2,5 a 34 p.p.: preço pouco confiável.
KALSHI = {
    2: (85.1, 9.5, 5.5),  # spread 1.0 p.p.
    3: (46.6, 25.2, 28.2),  # spread 1.5 p.p.
    4: (21.6, 25.6, 52.8),  # spread 1.0 p.p.
    5: (35.5, 27.0, 37.5),  # spread 2.0 p.p.
    6: (45.2, 28.9, 25.9),  # spread 1.0 p.p.
    7: (22.5, 21.8, 55.7),  # spread 1.0 p.p.
    8: (31.3, 28.0, 40.7),  # spread 3.5 p.p.
    9: (48.3, 25.4, 26.4),  # spread 1.0 p.p.
    10: (50.6, 31.8, 17.6),  # spread 15.5 p.p.
    11: (45.1, 26.8, 28.1),  # spread 2.0 p.p.
    12: (49.4, 25.6, 25.1),  # spread 4.5 p.p.
    13: (32.7, 31.8, 35.5),  # spread 23.0 p.p.
    14: (45.2, 25.6, 29.1),  # spread 2.0 p.p.
}

# Polymarket 22/11 ~20h45, só jogos europeus, volume quase zero (US$ 0 a 440): não usado como fonte.
# Jogo 1 (final da Libertadores, 90 min): sem mercado dos 90 min no Kalshi/Polymarket.
# ESTIMATIVA PROVISÓRIA a partir da Fox Sports (Palmeiras −118 / Estudiantes +348): empate obtido por
# diferença com margem de 5% → 51,6 / 27,2 / 21,3. Trocar por cotação de 3 vias assim que houver.
PROVISORIO = {1: (51.6, 27.2, 21.3)}
ODDS = [[round(100 / x, 2) for x in (KALSHI.get(i) or PROVISORIO[i])] for i in range(1, 15)]  # só para o relatório; o consenso usa FONTES

# Bolsa Vovoteca ("mercado europeu 22/11/26", cotas médias; imagem 1285-BOLSA.png lida em 23/11).
# Entra na média por decisão do João (17/11/2026), embora use o mesmo mercado das outras fontes.
# Traz o jogo 1 em 3 vias (2,00 / 3,25 / 4,70), que não existia no Kalshi.
BOLSA = {
    1: (2.00, 3.25, 4.70), 2: (1.18, 8.75, 19.50), 3: (2.06, 3.70, 3.20), 4: (3.55, 3.84, 2.13),
    5: (2.83, 3.63, 2.59), 6: (2.20, 3.56, 3.66), 7: (5.20, 4.33, 1.70), 8: (2.80, 3.30, 2.40),
    9: (2.06, 3.87, 3.85), 10: (1.60, 3.80, 5.60), 11: (2.08, 3.45, 3.30), 12: (2.14, 3.40, 3.25),
    13: (2.65, 3.30, 2.55), 14: (2.22, 3.75, 3.39),
}

FONTES = [
    {"nome": "Kalshi", "hora": "24/11 16h14 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Bolsa Vovoteca (cotas médias)", "hora": "22/11 (imagem lida 23/11)", "tipo": "odds", "dados": BOLSA},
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
    {"nome": "VovoEnquete", "n": 538, "hora": "22/11 (print do João)", "dados": {
        1: (66.17, 20.82, 13.01), 2: (89.22, 7.81, 2.97), 3: (47.21, 33.46, 19.33), 4: (14.68, 24.16, 61.15),
        5: (39.59, 31.78, 28.62), 6: (62.64, 27.14, 10.22), 7: (24.35, 25.09, 50.56), 8: (36.99, 23.79, 39.22),
        9: (53.35, 28.25, 18.40), 10: (63.94, 25.84, 10.22), 11: (49.81, 28.25, 21.93), 12: (68.59, 20.63, 10.78),
        13: (52.60, 25.09, 22.30), 14: (62.45, 23.79, 13.75)}},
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

COMP = {1: "Libertadores (final)", 2: "LaLiga", 3: "Brasileirão", 4: "Premier", 5: "LaLiga", 6: "LaLiga", 7: "Brasileirão", 8: "Brasileirão", 9: "Premier", 10: "Brasileirão", 11: "Brasileirão", 12: "Brasileirão", 13: "Brasileirão", 14: "LaLiga"}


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
        info = {i: {"data": "2026-11-28" if i in (1, 2, 3) else "2026-11-29", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-11-22 20h40 BRT (Kalshi)",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
