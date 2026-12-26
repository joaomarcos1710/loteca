"""
Loteca 1281 — domingo 08/11/2026. Prazo: 10h de 08/11 (Caixa).

Odds coletadas em 05/11/2026 (detalhes e links em relatorios/loteca-1281-relatorio.md):
  Jogos 1–7 : média de 13 casas no SportyTrader (jogo 6: 12 casas, 22bet excluída).
  Jogos 8–14: SportPesa (casa única, três vias).
  Base do modelo: MÉDIA das fontes em FONTES (Kalshi, SportyTrader/SportPesa, bet365, Bolsa Vovoteca).
  Checagem: cada fonte contra a média das outras (checar_fontes).

Premissa: jogos independentes. Base = Shin + AJ.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1281

JOGOS = [
    "Atlético de Madrid x Barcelona",
    "Brighton x Brentford",
    "Crystal Palace x Liverpool",
    "Sunderland x Chelsea",
    "Genoa x Milan",
    "Monza x Atalanta",
    "Real Sociedad x Rayo Vallecano",
    "Manchester United x Aston Villa",
    "Vasco x Palmeiras",
    "Inter x Como",
    "Brest x Lyon",
    "Ceará x América-MG",
    "Goiás x Ponte Preta",
    "Fiorentina x Juventus",
]

ODDS = [
    [3.70, 4.19, 1.83],   # 1  SportyTrader média 13
    [1.91, 3.86, 3.69],   # 2
    [5.10, 4.34, 1.59],   # 3
    [3.59, 3.63, 2.00],   # 4
    [4.59, 3.58, 1.80],   # 5
    [3.33, 3.78, 2.04],   # 6  (12 casas)
    [1.66, 4.18, 4.66],   # 7
    [2.22, 3.65, 3.15],   # 8  SportPesa
    [2.44, 3.15, 2.55],   # 9
    [1.89, 4.10, 3.75],   # 10
    [2.90, 3.55, 2.44],   # 11
    [1.63, 3.60, 4.50],   # 12
    [1.10, 7.20, 15.00],  # 13
    [3.50, 3.55, 2.12],   # 14
]

# Kalshi normalizado (05/11, ~18h BRT) — só checagem, não entra no cálculo.
KALSHI = {
    1: (25.5, 21.6, 52.9), 2: (49.0, 25.5, 25.5), 3: (16.7, 22.5, 60.8),
    4: (26.3, 25.3, 48.5), 5: (19.8, 26.7, 53.5), 6: (28.7, 24.8, 46.5),
    7: (56.9, 22.5, 20.6),
}

# ---------------------------------------------------------------------------
# FONTES DE MERCADO (cada uma separada; a base do modelo é a MÉDIA delas).
# Atenção: não são 100% independentes (casas copiam umas às outras; a Bolsa do
# Vovoteca é média de casas). A média reduz o ruído de uma fonte isolada.
# ---------------------------------------------------------------------------
FONTES = [
    {"nome": "Kalshi", "hora": "05/11 19h21 BRT (22h21 UTC)", "tipo": "prob", "dados": {
        1: (25.4, 21.4, 53.2), 2: (49.7, 24.6, 25.6), 3: (16.4, 22.4, 61.2), 4: (25.9, 25.9, 48.2),
        5: (19.6, 26.6, 53.8), 6: (29.0, 24.5, 46.5), 7: (57.2, 22.4, 20.4), 8: (44.7, 24.6, 30.7),
        9: (36.2, 28.6, 35.2), 10: (51.2, 22.4, 26.4), 11: (34.0, 27.5, 38.5), 12: (58.1, 23.7, 18.2),
        13: (87.5, 8.5, 4.0), 14: (26.9, 26.9, 46.2)}},
    {"nome": "SportyTrader (média 13 casas)", "hora": "05/11", "tipo": "odds",
     "dados": {i: tuple(ODDS[i - 1]) for i in range(1, 8)}},
    {"nome": "SportPesa", "hora": "05/11 ~13h", "tipo": "odds",
     "dados": {i: tuple(ODDS[i - 1]) for i in range(8, 15)}},
    {"nome": "bet365 (via Arena do AZ)", "hora": "05/11 19h", "tipo": "odds", "dados": {
        1: (3.70, 4.33, 1.83), 2: (1.90, 3.80, 3.70), 3: (5.25, 4.33, 1.60), 4: (3.75, 3.60, 1.95),
        5: (4.50, 3.60, 1.80), 6: (3.50, 3.60, 2.05), 7: (1.65, 4.20, 4.75), 8: (2.15, 3.60, 3.20),
        9: (2.50, 3.40, 2.65), 10: (1.91, 4.20, 3.40), 11: (2.80, 3.50, 2.45), 12: (1.61, 3.60, 4.75),
        13: (1.10, 8.00, 21.00), 14: (3.50, 3.60, 2.05)}},
    {"nome": "Bolsa Vovoteca (cotas médias)", "hora": "05/11", "tipo": "odds", "dados": {
        1: (3.90, 4.41, 1.90), 2: (1.98, 4.05, 3.80), 3: (5.40, 4.57, 1.66), 4: (3.80, 3.82, 2.06),
        5: (4.83, 3.73, 1.85), 6: (3.50, 4.01, 2.10), 7: (1.72, 4.33, 4.92), 8: (2.23, 3.94, 3.20),
        9: (2.45, 3.25, 2.66), 10: (1.91, 4.32, 3.94), 11: (2.92, 3.67, 2.50), 12: (1.62, 3.50, 5.00),
        13: (1.10, 7.50, 18.00), 14: (3.72, 3.70, 2.10)}},
]


def cenarios():
    """Cenários com base no CONSENSO das fontes (padrão desde 05/11/2026)."""
    return m.cenarios_consenso(FONTES, AJ)


# Ajustes por notícia (p.p.). Critério: só notícia CONFIRMADA e POSTERIOR às cotas.
# Em 05/11 nenhuma notícia cumpre os dois critérios (Mateta suspenso desde 01/11 e
# Lautaro fora já estavam precificados; rotações de quinta são antecipadas pelo mercado).
AJ = {}
MOTIVOS_AJ = {}

# Par do duplo decidido por evidência/multidão quando o par é "moeda" (gap < 2 p.p.).
# Preencher após o termômetro da multidão (radar Vovoteca). Ex.: {9: "1X"}
PAR = {}

TAGS = {
    1: "classico;tabu", 2: "rotacao", 3: "rotacao;desfalque-confirmado",
    4: "rotacao", 5: "rotacao", 6: "desfalques-multiplos;tabu", 7: "rotacao;tabu",
    8: "champions-meio-semana", 9: "copa;mata-mata;classico", 10: "desfalque-confirmado",
    11: "rotacao", 12: "serieB-reta-final", 13: "serieB-reta-final", 14: "rotacao;classico;tabu",
}
# Multidão (onde o público aposta). Serve para RATEIO e par-moeda; não é probabilidade.
# Cada enquete separada; MULTIDAO = média ponderada pelo nº de votos.
ENQUETES = [
    # Snapshot de 08/11 (print do João, 2303 votos) SUBSTITUI o de 05/11 (980 votos): é a mesma enquete,
    # os votos antigos já estão dentro dele. Somar os dois contaria os mesmos votos duas vezes.
    # Os snapshots anteriores (05/11, 07/11) ficam em radares/loteca-1281-vovoteca.md e no histórico do git.
    {"nome": "VovoEnquete", "n": 2303, "hora": "08/11 (print do João)", "dados": {
        1: (18.63, 25.40, 55.97), 2: (63.66, 27.79, 8.55), 3: (16.46, 20.97, 62.57), 4: (12.07, 18.71, 69.21),
        5: (19.41, 25.66, 54.93), 6: (20.06, 32.61, 47.33), 7: (72.34, 21.49, 6.17), 8: (56.32, 26.66, 17.02),
        9: (25.10, 33.78, 41.12), 10: (50.93, 27.79, 21.28), 11: (19.45, 31.05, 49.50), 12: (71.91, 19.97, 8.12),
        13: (80.63, 14.72, 4.65), 14: (20.32, 33.04, 46.63)}},
    {"nome": "Guia da Loteria", "n": 156, "hora": "05/11 19h35", "dados": {
        1: (19.0, 20.3, 60.8), 2: (61.5, 24.3, 14.2), 3: (17.6, 16.9, 65.5), 4: (11.4, 12.8, 75.8),
        5: (14.9, 18.2, 66.9), 6: (16.9, 31.8, 51.4), 7: (83.7, 10.9, 5.4), 8: (60.1, 18.9, 20.9),
        9: (19.6, 33.8, 46.6), 10: (46.6, 21.6, 31.8), 11: (15.5, 27.0, 57.4), 12: (81.9, 12.1, 6.0),
        13: (92.6, 4.1, 3.4), 14: (20.3, 31.8, 48.0)}},
]


# Sofascore "Quem vencerá?" (prints do João, 05/11 ~21h). NÃO entra na MULTIDAO:
# (1) é torcida global, não apostador da Loteca; (2) a pergunta induz a esquecer o empate
# (X de 7–14% contra 22–27% no mercado); (3) com 1k–42k votos dominaria a média ponderada.
# Uso: só como checagem de DIREÇÃO do viés da multidão (onde o favorito está inflado).
SOFASCORE = {"hora": "05/11 ~21h BRT (prints do João)", "dados": {
    1: (19, 8, 73, 42000), 2: (83, 10, 7, 7200), 3: (8, 7, 85, 9200), 4: (7, 7, 86, 12000),
    5: (9, 8, 83, 5500), 6: (13, 11, 76, 3200), 7: (83, 10, 7, 3400), 8: (45, 9, 46, 16000),
    9: (38, 8, 54, 6100), 10: (53, 12, 35, 11000), 11: (10, 14, 76, 2700), 12: (80, 8, 12, 939),
    13: (87, 7, 6, 974), 14: (15, 10, 75, 5000)}}  # (1, X, 2, votos; "42k" etc. arredondado pelo site)


def _multidao():
    # Trava: cada enquete precisa ter os 14 jogos e cada linha somar ~100%.
    for e in ENQUETES:
        faltam = sorted(set(range(1, 15)) - set(e["dados"]))
        assert not faltam, f"enquete {e['nome']} sem os jogos {faltam}"
        for j, v in e["dados"].items():
            assert abs(sum(v) - 100) < 0.6, f"enquete {e['nome']}, jogo {j}: soma {sum(v):.2f}"
    out = {}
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

COMP = {1: "LaLiga", 2: "Premier", 3: "Premier", 4: "Premier", 5: "Serie A", 6: "Serie A",
        7: "LaLiga", 8: "Premier", 9: "Copa do Brasil", 10: "Serie A", 11: "Ligue 1",
        12: "Série B", 13: "Série B", 14: "Serie A"}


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
        info = {i: {"data": "2026-11-08", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-11-05 (Kalshi 19h21 BRT)",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
