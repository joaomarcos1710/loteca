"""
Coleta preços do Kalshi (mercado de previsão regulado nos EUA, API pública e
documentada, sem login) para os jogos de uma data e grava um retrato com
horário em dados/odds/kalshi_<AAAA-MM-DD_HHMM>.csv.

Por que Kalshi: as casas de aposta de cota fixa estão suspensas no Brasil; o
Kalshi é acessível, tem API oficial e cada mercado é 1/X/2 em 90 minutos + acréscimos
(sem prorrogação/pênaltis) — a mesma regra da Loteca. Só LEITURA de preço; não apostar.

Probabilidade = ponto médio entre compra e venda (bid/ask) de cada resultado,
normalizado para somar 100%. Spread largo = mercado pouco líquido (ver coluna).

Uso: python3 scripts/kalshi.py 2026-11-08
"""

from __future__ import annotations

import csv
import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

BRT = ZoneInfo("America/Sao_Paulo")

API = "https://api.elections.kalshi.com/trade-api/v2"
UA = "loteca-analise/1.0 (uso pessoal)"
SERIES = {
    "KXEPLGAME": "Premier", "KXLALIGAGAME": "LaLiga", "KXSERIEAGAME": "Serie A",
    "KXLIGUE1GAME": "Ligue 1", "KXBUNDESLIGAGAME": "Bundesliga", "KXBRASILEIROGAME": "Brasileirão",
    "KXBRASILEIROBGAME": "Série B", "KXCOPADOBRASILGAME": "Copa do Brasil",
    "KXLIGAPORTUGALGAME": "Liga Portugal",  # incluída em 24/12/2026 (1291)
}
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(RAIZ, "dados", "odds")


def get(path, tentativas=3):
    req = urllib.request.Request(API + path, headers={"User-Agent": UA, "Accept": "application/json"})
    for t in range(tentativas):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429 or t == tentativas - 1:
                raise
            time.sleep(3 * (t + 1))  # limite de taxa: espera e tenta de novo


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def coletar(data):
    linhas = []
    for serie, comp in SERIES.items():
        try:
            d = get(f"/events?series_ticker={serie}&status=open&with_nested_markets=true&limit=200")
        except Exception as e:  # noqa: BLE001
            print(f"{serie}: falhou ({e})")
            continue
        for ev in d.get("events", []):
            mk = ev.get("markets") or []
            if len(mk) != 3:
                continue
            quando = mk[0].get("occurrence_datetime") or mk[0].get("expected_expiration_time") or ""
            # occurrence/expiration = início + ~3h (UTC). Início em Brasília = UTC - 3h - 3h.
            try:
                t = dt.datetime.fromisoformat(quando.replace("Z", "+00:00")) - dt.timedelta(hours=6)
            except ValueError:
                continue
            if t.date().isoformat() != data:
                continue
            res = {}
            for m in mk:
                bid, ask = f(m.get("yes_bid_dollars")), f(m.get("yes_ask_dollars"))
                last = f(m.get("last_price_dollars"))
                mid = (bid + ask) / 2 if bid and ask else last
                res[m.get("yes_sub_title")] = (mid, (ask - bid) if bid and ask else None, f(m.get("volume_fp") or m.get("volume")))
            empate = next((k for k in res if k.lower() == "tie"), None)
            times = [k for k in res if k != empate]
            titulo = ev.get("title", "")
            # mandante = o time citado primeiro no título ("A vs B")
            times.sort(key=lambda k: titulo.lower().find(k.lower()) if k.lower() in titulo.lower() else 99)
            if not empate or len(times) != 2 or None in (res[times[0]][0], res[empate][0], res[times[1]][0]):
                continue
            p = [res[times[0]][0], res[empate][0], res[times[1]][0]]
            s = sum(p)
            spread = max((res[k][1] or 0) for k in res)
            linhas.append({
                "coleta": dt.datetime.now(BRT).isoformat(timespec="minutes"), "competicao": comp,
                "evento": ev.get("event_ticker"), "inicio_brt": t.strftime("%d/%m %H:%M"),
                "mandante": times[0], "visitante": times[1],
                "p1": round(100 * p[0] / s, 1), "pX": round(100 * p[1] / s, 1), "p2": round(100 * p[2] / s, 1),
                "soma_bruta": round(100 * s, 1), "spread_max": round(100 * spread, 1),
            })
        time.sleep(1.5)
    return linhas


def main():
    data = sys.argv[1] if len(sys.argv) > 1 else dt.date.today().isoformat()
    linhas = coletar(data)
    if not linhas:
        print("Nenhum jogo encontrado nessa data.")
        return
    os.makedirs(DIR, exist_ok=True)
    arq = os.path.join(DIR, f"kalshi_{dt.datetime.now(BRT).strftime('%Y-%m-%d_%H%M')}_BRT.csv")
    with open(arq, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    print(f"{'comp':<15} {'início (BRT)':<12} {'mandante':<22} {'visitante':<22} {'1':>5} {'X':>5} {'2':>5} {'spread':>6}")
    for ln in sorted(linhas, key=lambda x: (x["competicao"], x["inicio_brt"])):
        print(f"{ln['competicao']:<15} {ln['inicio_brt']:<12} {ln['mandante']:<22} {ln['visitante']:<22} "
              f"{ln['p1']:5.1f} {ln['pX']:5.1f} {ln['p2']:5.1f} {ln['spread_max']:6.1f}")
    print(f"\nRetrato salvo em {os.path.relpath(arq, RAIZ)}")


if __name__ == "__main__":
    main()
