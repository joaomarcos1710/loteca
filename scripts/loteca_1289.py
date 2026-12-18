"""
Loteca 1289 — sábado 12/12 e domingo 13/12/2026 (concurso regular de fim de semana).
Registros: de quinta 10/12 até as 11h de sábado 12/12 (Palpites do Puga, Jornalheiros e ValorFinal, 08/12;
a página da Caixa ainda diz 14h: desatualizada. CONFIRMAR NO APP).
Grade (oficial, ordem do volante): 1 Man City x Chelsea · 2 Liverpool x Leeds · 3 Villarreal x Rayo · 4 Málaga x Barcelona ·
5 Como x Bologna (jogos 1–5 sábado) · 6 Lazio x Roma · 7 Arsenal x Bournemouth · 8 Brighton x Everton · 9 Atlético x Valencia ·
10 Inter x Torino · 11 Crystal Palace x Man United · 12 Lyon x Marseille · 13 Napoli x Milan · 14 Real Madrid x Osasuna (jogos 6–14 domingo).
Horários (BRT) conferidos contra o fuso da liga e o Kalshi (o Puga erra 5 deles em 1h).
Fonte por ora: só Kalshi (08/12 21h57 BRT, cobre os 14 jogos). Faltam: Polymarket, casas, Bolsa, enquete, notícias/escalações.
Prêmio estimado: R$ 1 mi (ValorFinal, 08/12).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1289

JOGOS = [
    "Manchester City x Chelsea", "Liverpool x Leeds United", "Villarreal x Rayo Vallecano", "Málaga x Barcelona",
    "Como x Bologna", "Lazio x Roma", "Arsenal x Bournemouth", "Brighton x Everton",
    "Atlético de Madrid x Valencia", "Inter de Milão x Torino", "Crystal Palace x Manchester United", "Lyon x Olympique de Marselha",
    "Napoli x Milan", "Real Madrid x Osasuna",
]

KALSHI = {  # 11/12 15h01 BRT
    1: (60.2, 20.4, 19.4), 2: (49.7, 25.6, 24.6), 3: (59.5, 22.0, 18.5), 4: (4.5, 7.5, 88.1), 5: (60.8, 23.6, 15.6), 6: (26.4, 26.4, 47.3), 7: (60.5, 23.0, 16.5), 8: (56.8, 23.6, 19.6), 9: (73.9, 16.6, 9.5), 10: (78.9, 13.6, 7.5), 11: (29.6, 24.6, 45.7), 12: (43.0, 27.5, 29.5), 13: (41.5, 28.5, 30.0), 14: (86.9, 8.5, 4.5),
}

# Polymarket 10/12 00h22 BRT (dados/odds/polymarket_1289_*.csv). Jogo 12 fora: volume de US$ 40 (mercado inexistente).
POLY = {  # 11/12 15h05 BRT; jogo 12 fora (volume baixo)
    1: (59.5, 21.5, 19.5), 2: (49.5, 25.5, 25.5), 3: (58.5, 22.5, 18.5), 4: (4.5, 7.5, 88.5), 5: (59.5, 24.0, 15.5), 6: (26.5, 26.5, 47.5), 7: (60.5, 23.5, 16.5), 8: (55.5, 24.5, 19.5), 9: (73.5, 17.5, 9.5), 10: (78.5, 13.5, 7.5), 11: (30.5, 25.5, 44.5), 13: (42.5, 28.5, 30.5), 14: (87.5, 8.5, 4.5),
}

# Casas: Clube da Aposta (09/12), odds decimais 1/X/2, só os 10 jogos que a página lista (fonte única; opinião+odds).
CASAS = {
    1: (1.55, 4.50, 4.97), 2: (1.80, 3.77, 4.15), 4: (15.00, 8.65, 1.14), 6: (3.45, 3.50, 2.04), 9: (1.31, 5.22, 8.88),
    10: (1.22, 6.45, 10.25), 11: (3.20, 3.75, 2.06), 12: (2.15, 3.60, 3.10), 13: (2.26, 3.40, 3.02), 14: (1.15, 8.20, 13.75),
}

# Bolsa Vovoteca 1289 (mercado europeu 10/12, lida na imagem 1289-BOLSA.png). Entra na média por decisão do João (17/11); não é independente.
BOLSA = {1: (61, 20, 19), 2: (53, 25, 22), 3: (58, 22, 20), 4: (4, 8, 88), 5: (60, 25, 15), 6: (27, 26, 47), 7: (60, 23, 17), 8: (57, 24, 19), 9: (74, 17, 9), 10: (78, 14, 8), 11: (29, 25, 46), 12: (44, 26, 30), 13: (42, 28, 30), 14: (85, 11, 4)}

ODDS = [[round(100 / x, 2) for x in KALSHI[i]] for i in range(1, 15)]  # só para o relatório; o consenso usa FONTES

FONTES = [
    {"nome": "Kalshi", "hora": "11/12 12h54 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "11/12 12h56 BRT", "tipo": "prob", "dados": POLY},
    {"nome": "Bolsa Vovoteca", "hora": "10/12 (mercado europeu)", "tipo": "prob", "dados": BOLSA},
    {"nome": "Casas (Clube da Aposta)", "hora": "09/12", "tipo": "odds", "dados": CASAS},
]


def cenarios():
    """Cenários com base no CONSENSO das fontes."""
    return m.cenarios_consenso(FONTES, AJ)


# Ajustes por notícia: zero no cartão (protocolo v1).
AJ = {}
MOTIVOS_AJ = {}
PAR = {}

TAGS = {i: "" for i in range(1, 15)}

# Multidão: VovoEnquete do 1289 ainda não saiu.
ENQUETES = []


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

COMP = {1: "Premier", 2: "Premier", 3: "LaLiga", 4: "LaLiga", 5: "Serie A", 6: "Serie A", 7: "Premier", 8: "Premier", 9: "LaLiga", 10: "Serie A", 11: "Premier", 12: "Ligue 1", 13: "Serie A", 14: "LaLiga"}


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
        info = {i: {"data": "2026-12-12" if i <= 5 else "2026-12-13", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-12-11 (Kalshi 15h01, Polymarket 15h05, casas e Bolsa; ver FONTES)",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
