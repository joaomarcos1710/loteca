"""
Loteca 1288 MS (meio de semana) — terça 08/12 e quarta 09/12/2026.
Registros: de segunda 07/12 até as 13h de terça 08/12 (Vovoteca/Caixa; confirmar no app).
Grade (oficial): 1 Palmeiras x Toluca (Copa Intercontinental, qua 14h, campo neutro) · 2 Viking x Feyenoord · 3 Roma x Sporting · 4 Aston Villa x PSG ·
5 Barcelona x Man City · 6 Bayern x Slavia Praga · 7 Man United x Leipzig · 8 Napoli x Brugge (jogos 2–8 terça) ·
9 Betis x Como (qua 14h45) · 10 Arsenal x Real Madrid · 11 Dortmund x Inter · 12 LASK x Fenerbahçe · 13 Liverpool x Porto · 14 PSV x Atlético (qua 17h).
Fontes: Polymarket (snapshot 06/12 23h40 BRT; Kalshi NÃO cobre Champions; jogos 8 e 9 com volume < US$ 700) + Bolsa Vovoteca (06/12).
Jogo 1: só a Bolsa tem preço (Polymarket sem mercado). Faltam: enquete, notícias/escalações, coleta final na terça de manhã.
GRAVAR a previsão de ganhadores e a aposta principal do Claude ANTES do prazo. Premissa: jogos independentes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1288

JOGOS = [
    "Palmeiras x Toluca", "Viking x Feyenoord", "Roma x Sporting", "Aston Villa x PSG",
    "Barcelona x Manchester City", "Bayern de Munique x Slavia Praga", "Manchester United x RB Leipzig", "Napoli x Club Brugge",
    "Real Betis x Como", "Arsenal x Real Madrid", "Borussia Dortmund x Inter de Milão", "LASK x Fenerbahçe",
    "Liverpool x Porto", "PSV x Atlético de Madrid",
]

# Polymarket 08/12 12h10 BRT (dados/odds/polymarket_1288_2026-12-08_1210_BRT.csv; antes 07/12 23h50). Brutos (soma ~100%); jogo 1 sem mercado.
POLY = {
    2: (46.5, 23.5, 30.5),
    3: (63.5, 20.5, 16.5),
    4: (26.5, 24.5, 49.5),
    5: (47.5, 22.5, 30.5),
    6: (82.5, 11.5, 6.5),
    7: (47.5, 22.5, 29.5),
    8: (52.5, 22.5, 25.5),
    9: (37.5, 25.5, 38.5),
    10: (43.5, 23.5, 32.5),
    11: (38.5, 24.5, 37.5),
    12: (33.5, 24.5, 41.5),
    13: (65.5, 19.5, 15.5),
    14: (28.5, 22.5, 49.5),
}

# Bolsa Vovoteca 1288 (mercado europeu 06/12; cotas médias). Entra na média por decisão do João (17/11); não é independente.
BOLSA = {
    1: (45, 26, 29),
    2: (40, 24, 36),
    3: (66, 19, 15),
    4: (25, 23, 52),
    5: (49, 21, 30),
    6: (84, 11, 5),
    7: (48, 22, 30),
    8: (54, 22, 24),
    9: (36, 24, 40),
    10: (43, 22, 35),
    11: (38, 28, 34),
    12: (34, 27, 39),
    13: (65, 20, 15),
    14: (29, 22, 49),
}

# Casas de apostas (comparadores públicos; coleta do Muse, 07/12 23h50-23h52 BRT, com casa e link por cotação).
# Média das odds das casas DISTINTAS por jogo. Retirados: duplicatas da família 1xBet (Betwinner/Megapari/Melbet com odds idênticas),
# linhas "melhor preço", médias de comparadores, OddsBrio (casa não identificada), Polymarket e Kalshi (já entram à parte).
_CASAS = {
    1: [(2.23, 3.44, 3.03), (2.21, 3.38, 3.21), (2.20, 3.35, 3.20), (2.25, 3.30, 3.10)],
    2: [(2.38, 4.00, 2.89), (2.27, 3.94, 2.84), (2.25, 3.80, 2.88)],
    3: [(1.53, 4.93, 6.26), (1.49, 4.72, 6.20), (1.47, 4.85, 5.75), (1.48, 4.50, 6.50)],
    4: [(3.75, 4.11, 1.98), (3.60, 4.00, 1.84), (3.60, 4.00, 1.85), (3.50, 4.00, 1.91)],
    5: [(2.02, 4.42, 3.40), (1.96, 4.39, 3.31), (1.93, 4.30, 3.20), (1.91, 4.50, 3.25), (1.86, 4.30, 3.35)],
    6: [(1.16, 9.75, 19.5), (1.14, 8.5, 17.0), (1.11, 9.4, 16.0), (1.16, 10.0, 12.0), (1.13, 8.0, 17.0), (1.14, 9.5, 15.0)],
    7: [(2.02, 4.37, 3.43), (1.95, 4.33, 3.25), (1.92, 4.20, 3.20), (1.98, 4.27, 3.41), (1.95, 3.90, 3.10), (2.00, 4.10, 3.25), (1.87, 4.33, 3.00)],
    8: [(1.84, 4.21, 4.26), (1.81, 4.16, 3.96), (1.80, 4.30, 3.90), (1.80, 4.20, 4.00)],
    9: [(2.75, 3.88, 2.54), (2.61, 3.79, 2.51), (2.66, 3.74, 2.45), (2.70, 3.95, 2.35), (2.60, 3.70, 2.50)],
    10: [(2.25, 3.95, 2.90), (2.20, 3.90, 2.85), (2.15, 4.20, 2.88), (2.20, 3.80, 2.90), (2.16, 3.80, 3.10)],
    11: [(2.58, 4.00, 2.70)],
    12: [(2.94, 3.78, 2.44), (2.86, 3.74, 2.35), (2.65, 3.90, 2.25), (2.93, 3.80, 2.35)],
    13: [(1.54, 4.93, 6.11), (1.50, 4.69, 6.00)],
    14: [(3.57, 4.21, 2.01)],
}
CASAS = {j: tuple(round(sum(x[k] for x in v) / len(v), 3) for k in range(3)) for j, v in _CASAS.items()}

ODDS = [[round(100 / x, 2) for x in (POLY.get(i) or BOLSA[i])] for i in range(1, 15)]  # só para o relatório; o consenso usa FONTES

FONTES = [
    {"nome": "Polymarket", "hora": "08/12 12h10 BRT", "tipo": "prob", "dados": POLY},
    {"nome": "Casas (comparadores)", "hora": "07/12 23h50 BRT", "tipo": "odds", "dados": CASAS},
    {"nome": "Bolsa Vovoteca", "hora": "06/12 (mercado europeu)", "tipo": "prob", "dados": BOLSA},
]


def cenarios():
    """Cenários com base no CONSENSO das fontes."""
    return m.cenarios_consenso(FONTES, AJ)


# Ajustes por notícia: zero no cartão (protocolo v1).
AJ = {}
MOTIVOS_AJ = {}
PAR = {}

TAGS = {i: "" for i in range(1, 15)}
TAGS[1] = "campo-neutro;so-90-minutos;semifinal-intercontinental"

# Multidão: VovoEnquete do 1288 ainda não saiu (sai a partir de segunda/terça).
ENQUETES = [
    {"nome": "VovoEnquete", "n": 1600, "hora": "07/12 17h (parcial; 'mais de 1.600 votos', print do João 23h32)", "dados": {
        1: (72, 19, 9), 2: (34, 35, 31), 3: (71, 18, 11), 4: (12, 15, 73), 5: (77, 18, 5),
        6: (86, 11, 3), 7: (53, 29, 18), 8: (72, 17, 11), 9: (41, 31, 28), 10: (34, 40, 26),
        11: (45, 30, 25), 12: (21, 33, 46), 13: (81, 14, 5), 14: (23, 27, 50),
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

COMP = {1: "Copa Intercontinental", **{i: "Champions" for i in range(2, 15)}}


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
        info = {i: {"data": "2026-12-08" if 2 <= i <= 8 else "2026-12-09", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-12-07 23h50 BRT (Polymarket + Bolsa)",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
