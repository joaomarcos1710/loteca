"""
Loteca 1285 (ESPECIAL) — sábado 28/11 e domingo 29/11/2026.
Prazo: sábado 28/11 (horário-limite a confirmar). Prêmio estimado R$ 1 milhão (EG News).
Sem ganhador de 14, a faixa principal vai para os 13.

PRELIMINAR (25/11): Kalshi (25/11 12h06, 13 jogos) + Polymarket (8 jogos) + Bolsa Vovoteca (22/11, 14 jogos).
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

# Kalshi 25/11 12h04-12h06 (dados/odds/kalshi_2026-11-25_1204 e _1206_BRT.csv), meio do spread.
# Jogos brasileiros (3, 7, 8, 10, 11, 12, 13) com spread de 2,5 a 34 p.p.: preço pouco confiável.
KALSHI = {
    2: (87.1, 8.5, 4.5),  # spread 1.0 p.p.
    3: (46.7, 24.7, 28.5),  # spread 1.5 p.p.
    4: (20.4, 25.4, 54.2),  # spread 1.0 p.p.
    5: (34.8, 26.9, 38.3),  # spread 2.0 p.p.
    6: (44.7, 29.6, 25.6),  # spread 1.0 p.p.
    7: (21.6, 20.9, 57.5),  # spread 1.0 p.p.
    8: (31.5, 26.4, 42.1),  # spread 1.5 p.p.
    9: (49.3, 25.4, 25.4),  # spread 1.0 p.p.
    10: (60.5, 23.2, 16.2),  # spread 2.0 p.p. (antes 7.0)
    11: (48.0, 26.1, 25.9),  # spread 1.5 p.p.
    12: (48.4, 25.6, 26.1),  # spread 2.5 p.p.
    13: (35.5, 28.0, 36.5),  # spread 2.0 p.p. (antes 10.5)
    14: (45.5, 25.8, 28.8),  # spread 2.0 p.p.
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

# Polymarket 25/11 ~12h10 BRT (scripts/polymarket.py adaptado), ponto médio, 3 vias. Volume quase zero nos
# jogos 1, 3, 14 (None); jogo 1 é a única cotação de 3 vias dos 90 min além da Bolsa.
POLY = {
    1: (47.5, 32.0, 21.0), 2: (87.5, 8.5, 4.5), 3: (46.5, 25.0, 28.5), 4: (20.5, 24.5, 55.5),
    5: (35.0, 27.5, 38.0), 6: (43.5, 30.5, 25.5), 7: (22.0, 22.0, 55.5), 8: (30.5, 27.0, 42.0),
    9: (49.5, 25.5, 25.5), 10: (60.0, 24.0, 16.0), 11: (48.5, 26.5, 26.5), 12: (49.0, 26.0, 26.0),
    14: (45.5, 26.5, 28.5),
}

FONTES = [
    {"nome": "Kalshi", "hora": "26/11 22h12-14 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "26/11 ~22h16 BRT", "tipo": "prob", "dados": POLY},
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
    {"nome": "VovoEnquete", "n": 3095, "hora": "27/11 noite (print do João; substitui o de 26/11, mesma enquete cumulativa)", "dados": {
        1: (60.19, 28.21, 11.60), 2: (86.11, 10.99, 2.91), 3: (44.56, 36.09, 19.36), 4: (13.73, 20.71, 65.56),
        5: (31.34, 37.45, 31.21), 6: (58.38, 30.34, 11.28), 7: (24.62, 27.43, 47.95), 8: (38.80, 29.31, 31.89),
        9: (56.80, 27.88, 15.32), 10: (57.80, 30.29, 11.95), 11: (49.21, 30.66, 20.13), 12: (59.87, 24.85, 15.28),
        13: (56.87, 27.08, 16.06), 14: (60.32, 26.75, 12.92)}},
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
