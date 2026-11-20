"""
Loteca 1284 (ESPECIAL) — sábado 21/11 e domingo 22/11/2026.
Prazo: sábado 21/11, 15h (programação oficial da Caixa, conferida em 16/11).
Prêmio estimado R$ 3,5 milhões (a confirmar). Sem ganhador de 14, o prêmio vai para os 13.

Fontes de mercado: Kalshi (16/11 23h36) e Polymarket (17/11 ~00h). Bolsa Vovoteca e
bet365 (Arena do AZ) entram quando saírem. Base = consenso (Shin) + AJ.
Premissa: jogos independentes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1284

JOGOS = [
    "Palmeiras x Flamengo", "Athletico-PR x Remo", "Bahia x Coritiba", "Atlético-MG x Boca Juniors",
    "Chapecoense x Cruzeiro", "Real Madrid x Celta", "Juventus x Venezia", "Barcelona x Villarreal",
    "Liverpool x Manchester United", "Fluminense x Mirassol", "Bragantino x Vasco", "Osasuna x Málaga",
    "Atalanta x Inter", "Getafe x Atlético de Madrid",
]

# Kalshi (jogos 6-14: dados/odds/kalshi_2026-11-19_2207_BRT.csv; 1-5: 18/11 20h02), meio do spread.
# Jogos brasileiros com spread de 11 a 27 p.p.: preço pouco confiável. Jogo 4 (final da
# Sul-Americana) não existe no Kalshi.
KALSHI = {
    1: (38.9, 27.8, 33.2),
    2: (59.2, 25.1, 15.7),
    3: (69.7, 18.5, 11.8),
    5: (15.5, 18.6, 65.9),
    6: (84.1, 10.4, 5.5),
    7: (72.4, 17.1, 10.6),
    8: (82.9, 10.6, 6.5),
    9: (55.0, 21.8, 23.3),
    10: (59.9, 23.2, 16.8),
    11: (39.8, 26.6, 33.6),
    12: (53.5, 25.8, 20.7),
    13: (18.5, 20.0, 61.5),
    14: (15.4, 22.4, 62.2),
}
# Polymarket (scripts/polymarket.py), ponto médio, 17/11 22h40 BRT. Jogos europeus: spread de 1 p.p.
# e volume de US$ 0,6 mil a 25 mil. Jogos brasileiros (1, 3, 5, 10, 11): spread de 11 a 39 p.p. e
# volume perto de zero, preço pouco confiável. Jogo 2 sem mercado. Jogo 4: a busca não achou o
# mercado em 17/11 22h40; fica o valor de 17/11 00h (volume US$ 121).
POLY = {
    1: (22.5, 25.5, 52.5),  # 20/11 00h BRT, apos noticia de Palmeiras reserva; vol US$ 52 mil, spread 1 p.p.
    3: (68.0, 18.5, 12.0),
    4: (27.0, 31.5, 43.5),
    5: (15.0, 20.5, 65.0),
    6: (84.5, 10.5, 5.5),
    7: (72.5, 17.5, 10.5),
    8: (81.5, 11.5, 6.5),
    9: (55.5, 22.5, 22.5),
    10: (55.5, 26.5, 21.0),
    11: (49.5, 27.0, 30.5),
    12: (53.5, 26.5, 21.0),
    13: (18.5, 20.5, 61.5),
    14: (14.5, 23.5, 62.5),
}
ODDS = [[round(100 / x, 2) for x in (KALSHI.get(i) or POLY[i])] for i in range(1, 15)]

FONTES = [
    {"nome": "Kalshi", "hora": "17/11 19h18 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "17/11 19h20 BRT", "tipo": "prob", "dados": POLY},
    # Clube da Aposta (clubedaposta.com, "atualizado em 16/11/2026"): odds "reunidas" de casa não
    # identificada (widget odds.show). Mesmos números citados no vídeo do canal LOTECA (15/11).
    {"nome": "Clube da Aposta (casa n/id.)", "hora": "16/11", "tipo": "odds", "dados": {
        1: (2.33, 3.22, 3.12), 2: (1.48, 4.20, 6.25), 3: (1.38, 4.75, 7.00), 4: (3.35, 3.00, 2.25),
        6: (1.19, 6.90, 13.00), 7: (1.35, 5.00, 7.80), 8: (1.20, 7.20, 10.50), 10: (1.70, 3.70, 4.70),
        11: (2.16, 3.50, 3.10), 12: (1.75, 3.60, 4.50)}},
    # bet365 via Arena do AZ, "Loteca 1284 - Cotações / Probabilidades" (imagem Cotacoes-Probabilidades-32.png,
    # atualização 19/11/2026 07h00). Jogo 12 Osasuna x Málaga com cota coerente (1,80), ao contrário da Bolsa.
    {"nome": "bet365 (via Arena do AZ)", "hora": "19/11 07h00", "tipo": "odds", "dados": {
        1: (2.87, 3.50, 2.20), 2: (1.49, 4.20, 5.75), 3: (1.50, 4.50, 6.70), 4: (3.50, 3.10, 2.20),
        5: (6.50, 4.50, 1.39), 6: (1.18, 7.50, 13.00), 7: (1.33, 5.25, 9.00), 8: (1.20, 7.50, 10.00),
        9: (1.73, 4.20, 4.20), 10: (1.70, 3.70, 4.70), 11: (2.17, 3.45, 3.10), 12: (1.80, 3.50, 4.50),
        13: (5.00, 4.33, 1.60), 14: (6.25, 3.90, 1.55)}},
    # Bolsa Vovoteca ("mercado europeu 17/11/26", cotas médias; imagem 1284-bolsa.png lida em 17/11 18h50).
    # Entra na média por decisão do João (17/11/2026), embora use o mesmo mercado das outras fontes.
    # Jogo 12 FORA: a imagem traz 3,27 / 4,06 / 2,16 (Málaga favorito), o inverso de Kalshi, Polymarket
    # e Clube da Aposta (Osasuna ~55%). Diferença de 25 p.p.: provável erro da imagem; conferir.
    {"nome": "Bolsa Vovoteca (cotas médias)", "hora": "17/11", "tipo": "odds", "dados": {
        1: (2.33, 3.40, 2.85), 2: (1.48, 4.20, 6.25), 3: (1.38, 4.75, 7.00), 4: (3.60, 3.26, 2.34),
        5: (5.00, 4.10, 1.60), 6: (1.24, 7.06, 14.60), 7: (1.40, 5.39, 8.80), 8: (1.24, 7.60, 12.40),
        9: (1.81, 4.35, 4.29), 10: (1.70, 3.70, 4.70), 11: (2.16, 3.50, 3.10),
        13: (4.69, 4.69, 1.70), 14: (5.85, 3.88, 1.70)}},
]


def cenarios():
    """Cenários com base no CONSENSO das fontes."""
    return m.cenarios_consenso(FONTES, AJ)


# Ajustes por notícia: nenhum ainda (coleta de notícias pendente).
AJ = {}
MOTIVOS_AJ = {}
PAR = {}

TAGS = {i: "" for i in range(1, 15)}
TAGS[4] = "final;so-90-minutos"

# Multidão: VovoEnquete 1284, 1.077 votos (print do João, 17/11 ~19h). Substitui o retrato de 565 votos
# (17/11 ~00h): é a mesma enquete, com votos cumulativos.
ENQUETES = [
    {"nome": "VovoEnquete", "n": 1822, "hora": "18/11 ~20h (print do João)", "dados": {
        1: (35.68, 41.99, 22.34), 2: (83.37, 12.35, 4.28), 3: (79.64, 15.86, 4.50), 4: (31.06, 41.66, 27.28),
        5: (7.79, 13.01, 79.20), 6: (85.40, 10.98, 3.62), 7: (82.00, 14.16, 3.84), 8: (84.30, 11.53, 4.17),
        9: (61.75, 29.75, 8.51), 10: (74.26, 19.43, 6.31), 11: (32.82, 40.01, 27.17), 12: (59.71, 33.81, 6.48),
        13: (15.59, 25.63, 58.78), 14: (8.51, 18.88, 72.61)}},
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

COMP = {1: "Brasileirão", 2: "Brasileirão", 3: "Brasileirão", 4: "Copa Sul-Americana (final)", 5: "Brasileirão", 6: "LaLiga", 7: "Serie A", 8: "LaLiga", 9: "Premier", 10: "Brasileirão", 11: "Brasileirão", 12: "LaLiga", 13: "Serie A", 14: "LaLiga"}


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
        info = {i: {"data": "2026-11-21" if i in (1, 3, 4, 5, 6) else "2026-11-22", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-11-16 23h36 BRT (Kalshi) + Polymarket 17/11 00h",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
