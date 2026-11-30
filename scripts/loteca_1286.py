"""
Loteca 1286 MS (meio de semana) — quarta-feira 02/12/2026.
Registros: de segunda 30/11 até as 14h de quarta 02/12 (horário a confirmar no app; o 1º jogo é às 15h).
Grade (Vovoteca, 29/11): 1 Barcelona x Atlético · 2 R. Sociedad x Real Madrid · 3 Brentford x Arsenal · 4 Newcastle x Man. United ·
5 Chelsea x Crystal Palace · 6 Liverpool x Sunderland · 7 Man. City x Leeds · 8 Athletico-PR x São Paulo · 9 Cruzeiro x Inter ·
10 Grêmio x Mirassol · 11 Bragantino x Fluminense · 12 Remo x Corinthians · 13 Santos x Botafogo · 14 Vasco x Vitória.
Última rodada (38ª) do Brasileirão: 7 jogos simultâneos às 21h30. Prêmio estimado e regra (regular ou especial): a confirmar.

PRELIMINAR (29/11 01h BRT): só Kalshi. Os 7 jogos brasileiros têm spread de 7,5 a 46 p.p.: preço pouco confiável.
Antes do corte: recoletar odds, Polymarket, Bolsa Vovoteca, enquete; checar escalação/rotação; GRAVAR a previsão de
ganhadores e a arrecadação (protocolo v1, métrica 2) ANTES do prazo. Premissa: jogos independentes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1286

JOGOS = [
    "Barcelona x Atlético de Madrid", "Real Sociedad x Real Madrid", "Brentford x Arsenal", "Newcastle x Manchester United",
    "Chelsea x Crystal Palace", "Liverpool x Sunderland", "Manchester City x Leeds", "Athletico-PR x São Paulo",
    "Cruzeiro x Internacional", "Grêmio x Mirassol", "Bragantino x Fluminense", "Remo x Corinthians",
    "Santos x Botafogo", "Vasco x Vitória",
]

# Kalshi 25/11 12h04-12h06 (dados/odds/kalshi_2026-11-25_1204 e _1206_BRT.csv), meio do spread.
# Jogos brasileiros (3, 7, 8, 10, 11, 12, 13) com spread de 2,5 a 34 p.p.: preço pouco confiável.
# Kalshi 29/11 01h BRT (dados/odds/kalshi_2026-11-29_0100_BRT.csv), meio do spread.
KALSHI = {
    1: (69.2, 16.4, 14.4),  # spread 1.0 p.p.
    2: (15.6, 17.6, 66.8),  # spread 1.0 p.p.
    3: (24.0, 25.5, 50.5),  # spread 2.0 p.p.
    4: (43.3, 24.4, 32.3),  # spread 1.0 p.p.
    5: (61.2, 21.4, 17.4),  # spread 1.0 p.p.
    6: (74.9, 15.6, 9.5),  # spread 1.0 p.p.
    7: (57.8, 22.6, 19.6),  # spread 1.0 p.p.
    8: (60.6, 23.4, 16.1),  # spread 1.5 p.p.
    9: (39.2, 26.6, 34.2),  # spread 2.5 p.p.
    10: (50.5, 25.5, 24.0),  # spread 1.0 p.p.
    11: (45.9, 26.3, 27.8),  # spread 3.0 p.p.
    12: (18.5, 24.1, 57.4),  # spread 2.0 p.p.
    13: (51.9, 23.8, 24.3),  # spread 1.5 p.p.
    14: (65.8, 20.1, 14.1),  # spread 1.0 p.p.
}
# Polymarket 30/11 ~07h30 BRT (jogo 8 sem mercado). Brutos, soma ~101%: a normalização fica por conta do consenso.
POLY = {
    1: (69.5, 16.5, 14.5),
    2: (14.5, 18.5, 66.5),
    3: (23.5, 25.5, 50.5),
    4: (43.5, 24.5, 31.5),
    5: (61.5, 20.5, 18.5),
    6: (74.5, 16.5, 9.5),
    7: (58.5, 22.5, 19.5),
    9: (40.5, 26.5, 34.5),
    10: (50.0, 25.5, 23.5),
    11: (44.5, 26.5, 26.0),
    12: (18.5, 25.0, 55.0),
    13: (52.0, 24.5, 23.5),
    14: (66.0, 20.5, 12.0),
}

ODDS = [[round(100 / x, 2) for x in KALSHI[i]] for i in range(1, 15)]  # só para o relatório; o consenso usa FONTES

FONTES = [
    {"nome": "Kalshi", "hora": "30/11 07h22 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "30/11 ~07h30 BRT", "tipo": "prob", "dados": POLY},
]


def cenarios():
    """Cenários com base no CONSENSO das fontes."""
    return m.cenarios_consenso(FONTES, AJ)


# Ajustes por notícia: zero no cartão (protocolo v1).
AJ = {}
MOTIVOS_AJ = {}
PAR = {}

TAGS = {i: "" for i in range(1, 15)}
for _i in range(8, 15):
    TAGS[_i] = "rodada-final;simultaneos-21h30"

# Multidão: VovoEnquete 1285, 538 votos (print do João, 22/11).
ENQUETES = [
    {"nome": "VovoEnquete", "n": 1003, "hora": "30/11 (print do João, 1003 votos; snapshot novo substitui o anterior)", "dados": {
        1: (76.37, 17.65, 5.98),
        2: (14.56, 20.34, 65.1),
        3: (14.16, 17.65, 68.2),
        4: (53.34, 26.42, 20.24),
        5: (78.86, 15.25, 5.88),
        6: (86.14, 10.57, 3.29),
        7: (80.46, 14.36, 5.18),
        8: (62.91, 28.12, 8.97),
        9: (68.99, 16.25, 14.76),
        10: (66.8, 24.83, 8.37),
        11: (41.28, 34.9, 23.83),
        12: (14.86, 19.24, 65.9),
        13: (73.18, 18.64, 8.18),
        14: (75.27, 17.05, 7.68),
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

COMP = {1: "LaLiga", 2: "LaLiga", 3: "Premier", 4: "Premier", 5: "Premier", 6: "Premier", 7: "Premier", 8: "Brasileirão", 9: "Brasileirão", 10: "Brasileirão", 11: "Brasileirão", 12: "Brasileirão", 13: "Brasileirão", 14: "Brasileirão"}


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
        info = {i: {"data": "2026-12-02", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-11-29 01h BRT (Kalshi)",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
