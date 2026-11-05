"""
Loteca 1281 — domingo 08/11/2026. Prazo: 10h de 08/11 (Caixa).

Odds coletadas em 05/11/2026 (detalhes e links em relatorios/loteca-1281-relatorio.md):
  Jogos 1–7 : média de 13 casas no SportyTrader (jogo 6: 12 casas, 22bet excluída).
  Jogos 8–14: SportPesa (casa única, três vias).
  Checagem: Kalshi (jogos 1–7), Oddspedia (melhores odds, 8–14).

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
# Multidão: enquete do Guia da Loteria (n=156, voto seco, autosselecionada), lida em 05/11 ~19h35.
# Serve para RATEIO e par-moeda; não é probabilidade. Atualizar no sábado 22h e domingo 08h30.
MULTIDAO = {
    1: (19.0, 20.3, 60.8), 2: (61.5, 24.3, 14.2), 3: (17.6, 16.9, 65.5), 4: (11.4, 12.8, 75.8),
    5: (14.9, 18.2, 66.9), 6: (16.9, 31.8, 51.4), 7: (83.7, 10.9, 5.4), 8: (60.1, 18.9, 20.9),
    9: (19.6, 33.8, 46.6), 10: (46.6, 21.6, 31.8), 11: (15.5, 27.0, 57.4), 12: (81.9, 12.1, 6.0),
    13: (92.6, 4.1, 3.4), 14: (20.3, 31.8, 48.0),
}
MULTIDAO_FONTE = "Guia da Loteria, enquete n=156, 05/11 19h35"

COMP = {1: "LaLiga", 2: "Premier", 3: "Premier", 4: "Premier", 5: "Serie A", 6: "Serie A",
        7: "LaLiga", 8: "Premier", 9: "Copa do Brasil", 10: "Serie A", 11: "Ligue 1",
        12: "Série B", 13: "Série B", 14: "Serie A"}


def checar_kalshi(cens):
    base = cens["base (Shin+AJ)"]
    print("\nChecagem com Kalshi (diferença em p.p., alerta se ≥ 3):")
    for j, k in KALSHI.items():
        d = [100 * base[j - 1][i] - k[i] for i in range(3)]
        al = "  <-- divergência" if max(abs(x) for x in d) >= 3 else ""
        print(f"  jogo {j:>2}: " + " ".join(f"{m.RES[i]} {d[i]:+5.1f}" for i in range(3)) + al)


if __name__ == "__main__":
    cens, saidas = m.relatorio(JOGOS, ODDS, AJ, MOTIVOS_AJ, PAR)
    checar_kalshi(cens)
    if "--registrar" in sys.argv:
        info = {i: {"data": "2026-11-08", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "SportyTrader média" if i <= 7 else "SportPesa",
                    "hora_odds": "2026-11-05",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, ODDS, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
