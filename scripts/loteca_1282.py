"""
Loteca 1282 — quinta 12/11 (jogos 1-7) e sexta 13/11/2026 (jogos 8-14), Liga das Nações.
Prazo: quinta 12/11, 13h (programação da Caixa via ValorFinal; Vovoteca).

Fontes de mercado (as duas usam o mercado europeu; não são independentes):
  Bolsa Vovoteca (cotas médias, 08/11) e bet365 via Arena do AZ (10/11 07h).
  Polymarket (mercado de previsão; snapshot 11/11 14h45) entra como terceira fonte.
  Kalshi não cobre esta rodada. Base = consenso (Shin) + AJ.
Premissa: jogos independentes.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402
import banco  # noqa: E402

N = 1282

JOGOS = [
    "Itália x França",
    "Turquia x Bélgica",
    "Albânia x Finlândia",
    "Inglaterra x Croácia",
    "República Tcheca x Espanha",
    "Montenegro x Letônia",
    "Armênia x Chipre",
    "Moldávia x Cazaquistão",
    "Bulgária x Islândia",
    "Luxemburgo x Estônia",
    "Holanda x Grécia",
    "Sérvia x Alemanha",
    "Escócia x Macedônia do Norte",
    "Eslovênia x Suíça",
]

# bet365 via Arena do AZ, atualização 10/11/2026 07h
ODDS = [
    [4.50, 4.00, 1.73], [3.70, 4.00, 1.90], [1.83, 3.40, 4.50], [1.27, 6.50, 9.00],
    [11.00, 7.50, 1.22], [1.30, 5.50, 9.00], [2.30, 3.25, 3.20], [2.63, 3.00, 2.88],
    [4.33, 3.60, 1.80], [2.15, 3.10, 3.50], [1.50, 4.50, 6.00], [10.00, 6.50, 1.25],
    [1.17, 7.00, 15.00], [5.50, 3.60, 1.65],
]

FONTES = [
    # Polymarket: mercado de previsão, regra de 90 min + acréscimos (igual à Loteca). API pública
    # gamma-api.polymarket.com (série uefa-nations-league), ponto médio de compra/venda, 11/11 14h45 BRT.
    # Liquidez baixa nos jogos menores (jogo 8: ~US$ 250 negociados); alta em 1, 4 e 5 (US$ 30-85 mil).
    {"nome": "Polymarket", "hora": "11/11 14h45 BRT", "tipo": "prob", "dados": {
        1: (24.5, 26.5, 49.5), 2: (23.5, 22.5, 53.5), 3: (50.5, 29.5, 20.5), 4: (79.5, 13.5, 7.5),
        5: (6.5, 11.5, 81.5), 6: (75.5, 16.5, 7.5), 7: (40.5, 28.5, 31.5), 8: (35.5, 31.5, 32.5),
        9: (20.5, 26.5, 52.5), 10: (44.5, 30.5, 25.5), 11: (63.5, 20.5, 15.5), 12: (8.5, 13.5, 77.5),
        13: (82.5, 12.5, 5.5), 14: (16.5, 25.5, 57.5)}},
    # Snapshot anterior (10/11 22h30): jogo 1 era 20,5/23,5/55,5. A França caiu 6 p.p. depois da
    # notícia de 11/11 (Mbappé não treinou, "em tratamento", Al Jazeera). Ver radar.
    {"nome": "bet365 (via Arena do AZ)", "hora": "10/11 07h", "tipo": "odds",
     "dados": {i: tuple(ODDS[i - 1]) for i in range(1, 15)}},
    {"nome": "Bolsa Vovoteca (cotas médias)", "hora": "08/11", "tipo": "odds", "dados": {
        1: (4.29, 3.90, 1.86), 2: (3.79, 4.00, 1.97), 3: (1.91, 3.40, 4.75), 4: (1.28, 7.00, 11.60),
        5: (20.00, 8.00, 1.18), 6: (1.37, 5.10, 9.70), 7: (2.30, 3.50, 3.33), 8: (2.75, 3.10, 2.91),
        9: (4.40, 3.60, 1.95), 10: (2.20, 3.30, 3.95), 11: (1.50, 5.10, 7.08), 12: (9.90, 6.50, 1.33),
        13: (1.24, 6.50, 18.00), 14: (5.82, 3.79, 1.68)}},
]


def cenarios():
    """Cenários com base no CONSENSO das fontes."""
    return m.cenarios_consenso(FONTES, AJ)


# Ajustes por notícia: nenhum. As notícias de 06-10/11 (Yamal e Oyarzabal fora, cortes da Croácia,
# Vlahović fora) são anteriores ou da mesma data das odds de 10/11 07h (radares/loteca-1282-vovoteca.md).
AJ = {}
MOTIVOS_AJ = {}
PAR = {}

TAGS = {
    1: "classico;desfalques-multiplos", 2: "", 3: "", 4: "desfalques-multiplos;rotacao",
    5: "rotacao;desfalque-confirmado", 6: "", 7: "", 8: "", 9: "", 10: "",
    11: "desfalques-multiplos", 12: "portoes-fechados;desfalque-confirmado", 13: "", 14: "",
}

# Multidão: VovoEnquete 1282 MS, 1299 votos (print do João, 10/11). A parcial de terça 13h (+1500 votos)
# tem os mesmos percentuais arredondados.
ENQUETES = [
    {"nome": "VovoEnquete", "n": 1299, "hora": "10/11 (print do João)", "dados": {
        1: (12.47, 23.33, 64.20), 2: (17.01, 23.02, 59.97), 3: (43.03, 33.72, 23.25), 4: (81.29, 13.93, 4.77),
        5: (7.24, 11.62, 81.14), 6: (52.89, 35.41, 11.70), 7: (53.43, 35.03, 11.55), 8: (39.65, 39.26, 21.09),
        9: (53.50, 23.63, 22.86), 10: (41.34, 31.79, 26.87), 11: (73.67, 18.17, 8.16), 12: (12.78, 17.78, 69.44),
        13: (80.06, 14.47, 5.47), 14: (12.32, 19.48, 68.21)}},
]

# App de placar "Quem vai ganhar?" (prints do João, 10/11 ~15h). NÃO entra na MULTIDAO.
SOFASCORE = {"hora": "10/11 ~15h BRT (prints do João)", "dados": {
    1: (13, 8, 79), 2: (22, 9, 69), 3: (64, 10, 26), 4: (83, 5, 12), 5: (3, 4, 93), 6: (83, 8, 9),
    7: (45, 15, 40), 8: (54, 16, 30), 9: (30, 10, 60), 10: (36, 12, 52), 11: (74, 9, 17), 12: (12, 5, 83),
    13: (88, 6, 6), 14: (12, 8, 80)}}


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
