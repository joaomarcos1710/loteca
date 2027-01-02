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
KALSHI = {  # 01/12 22h30 BRT (relógio do container; conferir)
    1: (69.2, 16.4, 14.4),
    2: (13.6, 16.6, 69.8),
    3: (24.6, 26.6, 48.7),
    4: (41.7, 24.6, 33.7),
    5: (61.8, 20.6, 17.6),
    6: (75.3, 16.2, 8.6),
    7: (58.8, 22.6, 18.6),
    8: (70.2, 19.0, 10.8),
    9: (41.6, 25.2, 33.2),
    10: (54.5, 24.1, 21.4),
    11: (60.6, 22.2, 17.2),
    12: (15.9, 22.4, 61.7),
    13: (57.5, 22.8, 20.3),
    14: (66.3, 20.4, 13.3),
}
# Polymarket 30/11 ~07h30 BRT (jogo 8 sem mercado). Brutos, soma ~101%: a normalização fica por conta do consenso.
POLY = {  # 01/12 22h30 BRT
    1: (69.5, 16.5, 14.5),
    2: (13.5, 16.5, 69.5),
    3: (24.5, 26.5, 49.5),
    4: (41.5, 24.5, 33.5),
    5: (62.5, 21.5, 17.5),
    6: (75.5, 16.5, 8.5),
    7: (58.5, 22.5, 18.5),
    8: (69.5, 19.5, 10.5),
    9: (41.5, 25.5, 33.5),
    10: (54.5, 24.5, 20.5),
    11: (60.5, 22.5, 17.0),
    12: (15.5, 22.5, 60.5),
    13: (57.5, 22.5, 20.5),
    14: (65.5, 20.5, 13.5),
}

# Bolsa Vovoteca, 'mercado europeu' de 29/11 (odds finais da Bolsa; soma 100 por jogo). Entra na média por decisão do João (17/11).
BOLSA = {
    1: (71, 16, 13),
    2: (15, 18, 67),
    3: (23, 26, 51),
    4: (41, 25, 34),
    5: (61, 21, 18),
    6: (73, 16, 11),
    7: (60, 22, 18),
    8: (60, 24, 16),
    9: (38, 26, 36),
    10: (51, 25, 24),
    11: (44, 27, 29),
    12: (19, 25, 56),
    13: (52, 24, 24),
    14: (66, 20, 14),
}

ODDS = [[round(100 / x, 2) for x in KALSHI[i]] for i in range(1, 15)]  # só para o relatório; o consenso usa FONTES

FONTES = [
    {"nome": "Kalshi", "hora": "01/12 22h30 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "01/12 ~22h30 BRT", "tipo": "prob", "dados": POLY},
    {"nome": "Bolsa Vovoteca", "hora": "29/11 (mercado europeu)", "tipo": "prob", "dados": BOLSA},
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
    {"nome": "VovoEnquete", "n": 2100, "hora": "terça 02/12 14h, PARCIAL (>2.100 votos; snapshot do agente Vovoteca; substitui a de 1.003)", "dados": {
        1: (76, 18, 6),
        2: (13, 19, 68),
        3: (13, 20, 67),
        4: (53, 28, 19),
        5: (78, 16, 6),
        6: (86, 11, 3),
        7: (80, 15, 5),
        8: (62, 29, 9),
        9: (66, 18, 16),
        10: (64, 27, 9),
        11: (42, 36, 22),
        12: (14, 20, 66),
        13: (73, 19, 8),
        14: (76, 17, 7),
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
