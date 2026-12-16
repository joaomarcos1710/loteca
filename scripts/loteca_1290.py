"""
Loteca 1290 — sábado 19/12, domingo 20/12 e segunda 21/12/2026 (concurso regular de fim de semana).

Grade e horários (BRT): imagem 1290-GRADE-2.png do Vovoteca (15/12) e post do Jornalheiros (11/12), iguais
jogo a jogo, mando incluído. Horários conferidos contra o horário em GMT de cada jogo no Oddslot
(15–16/12) e, no jogo 14, contra a página oficial da LaLiga (segunda 21/12, 21h na Espanha = 17h BRT).
⚠️ A página e a API da CAIXA bloqueiam o acesso a partir daqui (403): grade, prazo e sorteio NÃO foram
conferidos na fonte oficial. Prazo: Vovoteca diz 15h45 de sábado 19/12 (mudou das 10h); BNLData e Jornalheiros
dizem 15h. CONFIRMAR NO APP. Sorteio/apuração: terça 22/12 (BNLData). Prêmio estimado R$ 3,5 mi (BNLData, Vovoteca).

Fontes de mercado (Kalshi e Polymarket não acessíveis nesta sessão; vieram da sessão antiga, ver abaixo):
  - Casas (Oddslot): média das odds de BC.Game, Mostbet, BetWinner e 22Bet, cópias de 15/12 21h a 16/12 08h UTC.
    Jogo 14 sem tabela no Oddslot: melhores odds do comparador do Oddspedia (15/12; BetMGM e bet365).
  - Bolsa Vovoteca (mercado europeu 14/12, imagem 1290-BOLSA.png). Entra na média por decisão do João (17/11);
    não é independente.
Enquete (VovoEnquete) não coletada: só aparece para quem vota, e não votamos.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

N = 1290

JOGOS = [
    "Barcelona x Real Sociedad", "Roma x Juventus", "Fiorentina x Bologna", "Rayo Vallecano x Málaga",
    "Brighton x Ipswich", "Nottingham Forest x Everton", "Sunderland x Crystal Palace", "Torino x Cagliari",
    "Celta de Vigo x Atlético de Madrid", "Arsenal x Manchester United", "Genoa x Udinese", "Atalanta x Napoli",
    "Chelsea x Aston Villa", "Athletic Bilbao x Real Betis",
]

COMP = {1: "LaLiga", 2: "Serie A", 3: "Serie A", 4: "LaLiga", 5: "Premier League", 6: "Premier League",
        7: "Premier League", 8: "Serie A", 9: "LaLiga", 10: "Premier League", 11: "Serie A", 12: "Serie A",
        13: "Premier League", 14: "LaLiga"}
QUANDO = {1: "sáb 19/12 · 17h", 2: "sáb 19/12 · 16h45", 3: "dom 20/12 · 8h30", 4: "dom 20/12 · 10h",
          5: "dom 20/12 · 11h", 6: "dom 20/12 · 11h", 7: "dom 20/12 · 11h", 8: "dom 20/12 · 11h",
          9: "dom 20/12 · 12h15", 10: "dom 20/12 · 13h30", 11: "dom 20/12 · 14h", 12: "dom 20/12 · 16h45",
          13: "seg 21/12 · 17h", 14: "seg 21/12 · 17h"}

# Oddslot: odds decimais 1/X/2 por casa (BC.Game, Mostbet, BetWinner, 22Bet), na ordem lida em cada página.
_ODDSLOT = {
    1: [(1.12, 9.00, 16.00), (1.12, 8.00, 15.00), (1.15, 10.50, 18.50), (1.15, 9.00, 15.00)],
    2: [(1.91, 3.70, 3.90), (1.83, 3.70, 4.20), (1.99, 3.64, 4.22), (1.89, 3.55, 3.95)],
    3: [(2.24, 3.25, 3.20), (2.42, 3.44, 3.22), (2.35, 3.40, 3.05), (2.25, 3.40, 3.00)],
    4: [(1.67, 4.00, 5.00), (1.62, 4.00, 5.25), (1.68, 4.20, 5.44), (1.57, 4.20, 5.40)],
    5: [(1.32, 5.40, 8.60), (1.30, 5.75, 9.00), (1.40, 5.45, 8.60), (1.34, 5.20, 9.00)],
    6: [(2.18, 3.35, 3.45), (2.00, 3.30, 3.70), (2.13, 3.58, 3.76), (2.10, 3.30, 3.45)],
    7: [(2.25, 3.40, 3.00), (2.36, 3.47, 3.28), (2.37, 3.35, 3.00), (2.30, 3.30, 3.05)],
    8: [(2.02, 3.20, 3.90), (1.95, 3.40, 3.75), (2.11, 3.34, 4.12), (2.05, 3.20, 4.00)],
    9: [(4.15, 3.71, 1.98), (4.10, 3.50, 1.93), (4.20, 3.60, 1.85), (3.95, 3.55, 1.89)],
    10: [(1.33, 4.75, 8.50), (1.41, 5.45, 8.20), (1.37, 5.00, 8.25), (1.34, 5.40, 7.60)],
    11: [(2.24, 3.05, 3.40), (2.15, 3.20, 3.40), (2.28, 3.44, 3.50), (2.25, 3.20, 3.40)],
    12: [(2.88, 3.60, 2.20), (2.92, 4.00, 2.37), (2.82, 3.75, 2.32), (2.68, 3.80, 2.34)],
    13: [(1.99, 4.00, 3.78), (2.00, 3.80, 3.50), (1.90, 3.80, 3.50), (1.98, 3.75, 3.40)],
    14: [(2.00, 3.80, 3.60)],  # Oddspedia, melhores odds (BetMGM 1; bet365 X e 2), 15/12
}
CASAS = {j: tuple(round(sum(c[k] for c in v) / len(v), 3) for k in range(3)) for j, v in _ODDSLOT.items()}

# Bolsa Vovoteca 1290 (mercado europeu 14/12), percentuais lidos na imagem.
BOLSA = {1: (87, 9, 4), 2: (48, 27, 25), 3: (41, 29, 30), 4: (60, 22, 18), 5: (74, 16, 10), 6: (44, 29, 27),
         7: (41, 28, 31), 8: (49, 30, 21), 9: (23, 27, 50), 10: (72, 17, 11), 11: (42, 30, 28), 12: (35, 24, 41),
         13: (47, 26, 27), 14: (49, 25, 26)}


# Kalshi e Polymarket: coletados pela sessão antiga "Loteca" em 16/12, 13h35–13h40 BRT, a pedido do João
# (este ambiente não alcança os dois). Dados repassados pelo canal, não conferidos aqui na fonte.
KALSHI = {1: (87.1, 7.5, 5.5), 2: (51.2, 26.4, 22.4), 3: (42.5, 29.0, 28.5), 4: (61.5, 22.0, 16.5),
          5: (74.1, 16.4, 9.5), 6: (45.3, 28.4, 26.4), 7: (40.8, 28.9, 30.3), 8: (47.7, 29.6, 22.6),
          9: (22.0, 26.5, 51.5), 10: (70.9, 16.6, 12.6), 11: (42.5, 31.0, 26.5), 12: (35.5, 24.5, 40.0),
          13: (47.3, 25.4, 27.4), 14: (48.0, 25.5, 26.5)}
# Polymarket: volume em US$ no comentário. Jogos 3 (US$ 159) e 11 (US$ 57) ficam FORA da média
# (liquidez muito baixa, < US$ 200); no jogo 3 o preço é idêntico ao do Kalshi.
POLY_VOL = {1: 17726, 2: 1054, 3: 159, 4: 930, 5: 1195, 6: 939, 7: 989, 8: 565, 9: 2187, 10: 33079, 11: 57,
            12: 1644, 13: 2289, 14: 440}
_POLY = {1: (87.5, 7.5, 5.5), 2: (50.5, 26.5, 22.5), 3: (42.5, 29.0, 28.5), 4: (61.5, 22.5, 16.5),
         5: (74.5, 16.5, 9.5), 6: (45.5, 28.5, 26.5), 7: (41.0, 29.5, 30.5), 8: (47.5, 29.5, 23.0),
         9: (22.5, 26.5, 51.5), 10: (71.5, 16.5, 12.5), 11: (42.5, 31.5, 26.5), 12: (35.5, 24.5, 40.0),
         13: (47.5, 25.5, 27.5), 14: (48.5, 25.5, 26.5)}
POLY = {j: v for j, v in _POLY.items() if POLY_VOL[j] >= 200}

FONTES = [
    {"nome": "Casas (Oddslot; jogo 14 Oddspedia)", "hora": "15/12 18h a 16/12 05h BRT", "tipo": "odds", "dados": CASAS},
    {"nome": "Bolsa Vovoteca", "hora": "14/12 (mercado europeu)", "tipo": "prob", "dados": BOLSA},
    {"nome": "Kalshi", "hora": "16/12 13h35–13h40 BRT (via sessão Loteca)", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "16/12 13h35–13h40 BRT (via sessão Loteca)", "tipo": "prob", "dados": POLY},
]

ODDS = [list(CASAS[i]) for i in range(1, 15)]
AJ = {}          # ajuste por notícia: zero no cartão (decisão do João, 17/11)
MOTIVOS_AJ = {}
PAR = {}
ENQUETES = []
MULTIDAO = {j: ("", "", "") for j in range(1, 15)}


def cenarios():
    return m.cenarios_consenso(FONTES, AJ)


if __name__ == "__main__":
    print("Fontes por jogo (Shin), média e dispersão (máx − mín):")
    for j, (med, disp, ps) in enumerate(m.consenso(FONTES), 1):
        al = "  <-- fontes discordam ≥ 3 p.p." if max(disp) >= 0.03 else ""
        print(f"  {j:>2} {JOGOS[j-1]:<36} média {' / '.join(f'{100 * x:4.1f}' for x in med)} | "
              f"disp {' / '.join(f'{100 * x:3.1f}' for x in disp)}{al}")
