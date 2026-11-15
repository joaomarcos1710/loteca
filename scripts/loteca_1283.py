"""
Loteca 1283 — segunda 16/11 (jogos 2-6) e terça 17/11/2026 (jogos 1, 7-14).
Liga das Nações (rodada 6), amistoso Singapura x Brasil e eliminatória da Copa Africana.
Prazo: segunda 16/11, 15h (programação oficial da Caixa, conferida em 13/11).

Fontes de mercado: Polymarket (13/11 20h50 BRT) e Bolsa Vovoteca (13/11).
bet365 (Arena do AZ) entra quando sair. Kalshi não cobre a rodada.
Base = consenso (Shin) + AJ. Premissa: jogos independentes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1283

JOGOS = [
    "Singapura x Brasil",
    "Gibraltar x Malta",
    "Alemanha x Holanda",
    "Grécia x Sérvia",
    "Macedônia do Norte x Eslovênia",
    "Suíça x Escócia",
    "Dinamarca x Noruega",
    "País de Gales x Portugal",
    "Bósnia x Romênia",
    "Hungria x Irlanda do Norte",
    "Israel x Áustria",
    "Polônia x Suécia",
    "Ucrânia x Geórgia",
    "Quênia x África do Sul",
]

# Polymarket, ponto médio (outcomePrices), 15/11/2026 11h51 BRT (snapshots anteriores no histórico do git).
# API pública gamma-api.polymarket.com. Regra: 90 min + acréscimos.
# Snapshot anterior (13/11 20h50): 1 (1.5,3.0,95.6) 2 (11.0,29.5,56.5) 3 (51.5,22.5,26.5) 4 (67.5,20.5,13.5)
#   5 (14.5,26.0,60.0) 6 (55.5,26.5,18.5) 7 (38.0,24.5,38.0) 8 (10.5,18.5,71.5) 9 (58.5,26.0,14.5)
#   10 (51.0,34.5,18.0) 11 (15.5,25.5,62.0) 12 (40.0,34.0,43.5) 13 (44.5,32.0,27.5) 14 (22.5,25.0,54.0)
# Liquidez (maior volume do jogo, US$): 1: 1.433 · 2: 416 · 3: 6.718 · 4: 1.213 · 5: 3.345 · 6: 4.505 · 7: 2.427
#   8: 10.869 · 9: 823 · 10: 203 · 11: 2.986 · 12: 772 · 13: 83 · 14: 25 (13 e 14: quase sem negócio).
POLY = {
    1: (1.4, 3.0, 96.4), 2: (11.5, 24.0, 65.0), 3: (50.5, 22.5, 26.5), 4: (67.5, 19.5, 13.5),
    5: (13.5, 23.5, 62.5), 6: (55.5, 25.5, 18.5), 7: (40.5, 24.5, 36.5), 8: (13.5, 18.5, 66.5),
    9: (50.5, 25.5, 23.5), 10: (50.0, 28.5, 22.0), 11: (21.5, 23.5, 55.5), 12: (43.0, 26.5, 32.0),
    13: (43.5, 28.5, 29.0), 14: (18.5, 31.0, 51.5),
}

# Sem casa de apostas ainda: ODDS = odds justas do Polymarket normalizado (só para o relatório).
ODDS = [[round(sum(POLY[i]) / x, 2) for x in POLY[i]] for i in range(1, 15)]

FONTES = [
    {"nome": "Polymarket", "hora": "15/11 11h51 BRT", "tipo": "prob", "dados": POLY},
    # Bolsa Vovoteca (cotas médias do mercado europeu, 13/11), imagem 1283-bolsa-2.png lida em 14/11.
    # Mesmo mercado europeu: checagem, não fonte independente das casas.
    {"nome": "Bolsa Vovoteca (cotas médias)", "hora": "13/11", "tipo": "odds", "dados": {
        1: (20.00, 11.00, 1.13), 2: (5.90, 4.00, 1.80), 3: (1.80, 4.00, 3.80), 4: (1.40, 4.50, 6.50),
        5: (5.33, 3.40, 1.64), 6: (1.49, 4.30, 6.20), 7: (2.40, 3.80, 2.42), 8: (7.50, 5.00, 1.32),
        9: (1.71, 3.50, 4.50), 10: (1.84, 3.25, 4.60), 11: (4.75, 4.20, 1.55), 12: (2.28, 3.40, 2.80),
        13: (2.10, 3.33, 3.20), 14: (5.30, 3.50, 1.71)}},
    # bet365 via Arena do AZ (imagem Cotacoes-Probabilidades-22.png, "Atualização 14.11.2026 às 19:00h"),
    # já depois da rodada 5. Jogo 1 fica de fora: a imagem mostra o Brasil a 1,00 (cota arredondada,
    # impossível como probabilidade) e não inventamos a casa decimal.
    {"nome": "bet365 (via Arena do AZ)", "hora": "14/11 19h", "tipo": "odds", "dados": {
        2: (8.50, 3.90, 1.45), 3: (1.85, 4.00, 3.80), 4: (1.45, 4.75, 6.50), 5: (6.25, 3.60, 1.57),
        6: (1.70, 3.70, 5.00), 7: (2.55, 3.50, 2.70), 8: (7.50, 5.25, 1.36), 9: (1.70, 3.60, 5.00),
        10: (1.90, 3.40, 3.50), 11: (5.00, 4.00, 1.60), 12: (2.30, 3.40, 2.90), 13: (2.20, 3.40, 3.10),
        14: (4.60, 3.15, 1.77)}},
]


def cenarios():
    """Cenários com base no CONSENSO das fontes."""
    return m.cenarios_consenso(FONTES, AJ)


# Ajustes por notícia: nenhum ainda (coleta de notícias pendente).
AJ = {}
MOTIVOS_AJ = {}
PAR = {}

TAGS = {i: "" for i in range(1, 15)}
TAGS[1] = "amistoso;rotacao"
TAGS[6] = "sem-nada-em-jogo"  # Suíça já campeã do B1
TAGS[9] = "sem-nada-em-jogo"  # Bósnia já garantida em 2º no B4
TAGS[11] = "sem-nada-em-jogo"  # Áustria já campeã do B3
TAGS[12] = "sem-nada-em-jogo"  # Suécia já campeã do B4

# Multidão: VovoEnquete 1283 FS, 1810 votos (print do João, 15/11 ~12h).
ENQUETES = [
    {"nome": "VovoEnquete", "n": 1810, "hora": "15/11 ~12h (print do João)", "dados": {
        1: (5.47, 10.39, 84.14), 2: (31.38, 41.22, 27.40), 3: (52.10, 32.15, 15.75), 4: (65.30, 19.94, 14.75),
        5: (26.91, 27.02, 46.08), 6: (67.51, 22.15, 10.33), 7: (36.30, 29.78, 33.92), 8: (10.39, 14.70, 74.92),
        9: (52.93, 26.80, 20.28), 10: (48.56, 30.33, 21.10), 11: (22.93, 23.98, 53.09), 12: (36.57, 28.62, 34.81),
        13: (60.33, 25.47, 14.20), 14: (13.87, 22.98, 63.15)}},
]

# App de placar Sofascore, "Quem vai ganhar?" (prints do João, 14/11 22h17-22h25). NÃO entra na MULTIDAO.
SOFASCORE = {"hora": "14/11 22h20 BRT (prints do João)", "dados": {
    1: (9, 9, 82), 2: (23, 13, 64), 3: (54, 14, 32), 4: (72, 8, 20), 5: (20, 11, 69), 6: (76, 10, 14),
    7: (29, 13, 58), 8: (10, 7, 83), 9: (78, 5, 17), 10: (76, 10, 14), 11: (12, 8, 80), 12: (50, 9, 41),
    13: (61, 11, 28), 14: (20, 13, 67)}}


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

COMP = {i: "Liga das Nações" for i in range(1, 15)}
COMP[1] = "Amistoso"
COMP[14] = "Eliminatórias da Copa Africana"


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
        info = {i: {"data": "2026-11-16" if i in (2, 3, 4, 5, 6) else "2026-11-17", "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-11-15 11h51 BRT (Polymarket) + Bolsa 13/11",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
