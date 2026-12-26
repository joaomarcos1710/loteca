"""
Loteca 1291 — sábado 26/12 a terça 29/12/2026 (a "saideira de 2026"; prêmio estimado R$ 600 mil).

Grade e horários (BRT): imagem 1291-grade.png do Vovoteca (22/12) e post do Jornalheiros (18/12), iguais
jogo a jogo, mando incluído; horários conferidos com o início de cada jogo no Kalshi.
Prazo: sábado 26/12/2026 às 11h (Vovoteca e Jornalheiros; a Caixa diz "vendas até 26/12/2026" e, no texto
genérico da página, "14h de sábado"). CONFIRMAR NO APP.
Prêmio estimado R$ 600.000 (página da Caixa, 24/12). Sorteio: terça 29/12 (a conferir).

Fontes de mercado (coleta de quinta 24/12, 13h34–13h36 BRT para Kalshi; 24/12 ~13h40 para Polymarket):
  - Kalshi (série KXLIGAPORTUGALGAME incluída no kalshi.py nesta data): os 14 jogos. Spread de 1 a 3 p.p.
  - Polymarket: os 14 jogos, mas FORA da média os jogos 11 e 12 (volume somado das 3 pontas < US$ 200).
    O jogo 10 fica, com ressalva: empate US$ 16 e visitante US$ 10 de volume; preço igual ao Kalshi (±0,5).
  - Bolsa Vovoteca (mercado europeu de 22/12, imagem 1290-BOLSA-1.png do post do 1291, cabeçalho "LOTECA 1291").
    Entra na média por decisão do João (17/11); não é independente.
  - NÃO coletado: casas (Oddslot), indisponível nesta sessão. Fica de fora; refrescar na sexta.
Enquete (VovoEnquete) não coletada: só aparece para quem vota, e não votamos.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

N = 1291

JOGOS = [
    "Newcastle x Manchester City", "Everton x Sunderland", "Fulham x Brighton", "Ipswich x Brentford",
    "Tottenham x Bournemouth", "Hull City x Liverpool", "Coventry City x Chelsea",
    "Manchester United x Nottingham Forest", "Crystal Palace x Arsenal", "Santa Clara x Estrela da Amadora",
    "Marítimo x Braga", "Gil Vicente x Arouca", "Porto x Nacional", "Benfica x Sporting",
]

COMP = {**{j: "Premier League" for j in range(1, 10)}, **{j: "Liga Portugal" for j in range(10, 15)}}
QUANDO = {1: "sáb 26/12 · 17h", 2: "sáb 26/12 · 12h", 3: "sáb 26/12 · 12h", 4: "sáb 26/12 · 12h",
          5: "sáb 26/12 · 12h", 6: "sáb 26/12 · 14h30", 7: "dom 27/12 · 11h", 8: "dom 27/12 · 13h30",
          9: "dom 27/12 · 16h", 10: "dom 27/12 · 12h30", 11: "seg 28/12 · 15h", 12: "seg 28/12 · 15h45",
          13: "seg 28/12 · 17h45", 14: "ter 29/12 · 17h45"}

# Bolsa Vovoteca 1291 (mercado europeu 22/12), percentuais lidos na imagem. Cotas médias na imagem:
# 1: 3,82/4,07/1,83 · 2: 1,86/3,40/4,47 · 3: 4,05/3,65/1,88 · 4: 4,57/4,20/1,68 · 5: 2,20/3,57/3,15 ·
# 6: 5,87/4,49/1,52 · 7: 4,70/4,42/1,63 · 8: 2,07/3,80/3,25 · 9: 6,77/4,75/1,44 · 10: 2,05/3,45/3,62 ·
# 11: 5,32/3,80/1,64 · 12: 2,08/3,37/3,65 · 13: 1,10/9,07/32,00 · 14: 1,68/4,25/4,49.
BOLSA = {1: (25, 23, 52), 2: (51, 28, 21), 3: (23, 26, 51), 4: (20, 22, 58), 5: (43, 27, 30), 6: (16, 21, 63),
         7: (20, 21, 59), 8: (46, 25, 29), 9: (13, 20, 67), 10: (47, 27, 26), 11: (17, 25, 58), 12: (46, 28, 26),
         13: (88, 9, 3), 14: (57, 22, 21)}

# Kalshi 25/12 15h01–15h03 BRT (ponto médio bid/ask, normalizado a 100). Marítimo = "Madeira" e
# Gil Vicente = "Vicente Barcelos" nos nomes do Kalshi.
KALSHI = {1: (24.4, 23.4, 52.2), 2: (50.2, 28.4, 21.4), 3: (22.4, 25.4, 52.2), 4: (19.4, 22.4, 58.2), 5: (42.5, 27.5, 30.0), 6: (14.6, 19.6, 65.8), 7: (19.6, 21.6, 58.8), 8: (47.3, 25.4, 27.4), 9: (11.6, 18.6, 69.8), 10: (49.3, 27.4, 23.4), 11: (17.1, 24.6, 58.3), 12: (47.2, 28.4, 24.4), 13: (88.9, 7.5, 3.5), 14: (58.2, 21.9, 19.9)}

# Polymarket 24/12 (ponto médio bid/ask). Volume somado das 3 pontas, em US$. Entra só com >= US$ 200.
POLY_VOL = {1: 54982, 2: 12041, 3: 42092, 4: 31627, 5: 5241, 6: 65832, 7: 52227, 8: 90496, 9: 59537, 10: 808, 11: 195, 12: 117, 13: 1293, 14: 743}
_POLY = {1: (24.5, 23.5, 51.5), 2: (50.5, 27.5, 21.5), 3: (22.5, 25.5, 52.5), 4: (19.5, 22.5, 58.5), 5: (43.5, 27.5, 29.5), 6: (14.5, 20.5, 65.5), 7: (19.5, 21.5, 58.5), 8: (46.5, 25.5, 27.5), 9: (11.5, 19.5, 69.5), 10: (49.5, 27.5, 23.5), 11: (17.0, 24.0, 58.5), 12: (47.5, 29.0, 24.5), 13: (89.0, 7.5, 3.2), 14: (58.0, 22.0, 20.0)}
POLY = {j: v for j, v in _POLY.items() if POLY_VOL[j] >= 200}

FONTES = [
    {"nome": "Bolsa Vovoteca", "hora": "22/12 (mercado europeu)", "tipo": "prob", "dados": BOLSA},
    {"nome": "Kalshi", "hora": "25/12 15h01–15h03 BRT", "tipo": "prob", "dados": KALSHI},
    {"nome": "Polymarket", "hora": "25/12 ~15h10 BRT", "tipo": "prob", "dados": POLY},
]

ODDS = [[round(100 / x, 3) for x in KALSHI[i]] for i in range(1, 15)]  # só para o banco; consenso vem de FONTES
AJ = {}          # ajuste por notícia: zero no cartão (decisão do João, 17/11)
MOTIVOS_AJ = {}
PAR = {}
ENQUETES = []
MULTIDAO = {j: ("", "", "") for j in range(1, 15)}


def cenarios():
    return m.cenarios_consenso(FONTES, AJ)


def checar_fontes():
    """Cada fonte contra a média das OUTRAS, nos 14 jogos (alerta se ≥ 3 p.p.)."""
    al = m.comparar_fontes(FONTES)
    print("\nCada fonte x média das outras (alerta se ≥ 3 p.p.):")
    if not al:
        print("  nenhuma fonte se afasta 3 p.p. ou mais das demais em nenhum jogo")
    for j, nm, d in al:
        print(f"  jogo {j:>2} · {nm}: " + " ".join(f"{m.RES[i]} {100 * d[i]:+5.1f}" for i in range(3)))
    return al


TAGS = {j: "" for j in range(1, 15)}
DATAS = {**{j: "2026-12-26" for j in range(1, 7)}, **{j: "2026-12-27" for j in range(7, 11)},
         **{j: "2026-12-28" for j in range(11, 14)}, 14: "2026-12-29"}


if __name__ == "__main__":
    cens, saidas = m.relatorio(JOGOS, ODDS, AJ, MOTIVOS_AJ, PAR, cens=cenarios())
    print("\nFontes por jogo (Shin), média e dispersão (máx − mín):")
    for j, (med, disp, ps) in enumerate(m.consenso(FONTES), 1):
        alerta = "  <-- fontes discordam ≥ 3 p.p." if max(disp) >= 0.03 else ""
        print(f"  {j:>2} média {' / '.join(f'{100 * x:4.1f}' for x in med)} | dispersão "
              f"{' / '.join(f'{100 * x:3.1f}' for x in disp)} | n={len(ps)}{alerta}")
    checar_fontes()
    if "--registrar" in sys.argv:
        import banco  # noqa: E402
        base = cens["base (Shin+AJ)"]
        odds_justas = [[round(1 / x, 3) for x in p] for p in base]
        info = {i: {"data": DATAS[i], "competicao": COMP[i], "tags": TAGS[i],
                    "fonte_odds": "consenso: " + " + ".join(f["nome"] for f in FONTES if i in f["dados"]) + " (odds justas = 1/p)",
                    "hora_odds": "2026-12-24 (Kalshi 13h34, Polymarket ~13h40, Bolsa Vovoteca 22/12; ver FONTES)",
                    "multidao1": MULTIDAO[i][0], "multidaoX": MULTIDAO[i][1], "multidao2": MULTIDAO[i][2]}
                for i in range(1, 15)}
        banco.registrar_previsoes(N, JOGOS, odds_justas, cens, AJ, MOTIVOS_AJ, info)
        print(f"\nPrevisões do {N} gravadas em dados/jogos.csv")
