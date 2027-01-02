"""
Baixa resultados + odds (abertura e fechamento) do football-data.co.uk para
dados/fd/ (não versionado: refaz-se com este script).

Fonte: https://www.football-data.co.uk (gratuito; dados de resultados, chutes, xG
na Premier, odds de várias casas). Uso pessoal e de referência, com crédito à fonte.
Download simples, User-Agent honesto, sem contornar nada.

Uso:
  python3 scripts/dados_fd.py                  # ligas e temporadas padrão
  python3 scripts/dados_fd.py --temporadas 2627 2526 2425
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import time
import urllib.request

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(RAIZ, "dados", "fd")
BASE = "https://football-data.co.uk"
UA = "loteca-analise/1.0 (uso pessoal)"

# Códigos do football-data: E0 Premier, E1 Championship, SP1 LaLiga, I1 Serie A, F1 Ligue 1, D1 Bundesliga
LIGAS = ["E0", "E1", "SP1", "I1", "F1", "D1"]
TEMPORADAS = ["2627", "2526", "2425"]
EXTRAS = {"BRA.csv": "/new/BRA.csv"}  # Brasileirão Série A 2012–hoje (só fechamento)


def baixar(url, destino):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        dados = r.read()
    with open(destino, "wb") as f:
        f.write(dados)
    return len(dados)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--temporadas", nargs="*", default=TEMPORADAS)
    ap.add_argument("--ligas", nargs="*", default=LIGAS)
    a = ap.parse_args()
    os.makedirs(DIR, exist_ok=True)
    alvos = {f"{t}_{lg}.csv": f"/mmz4281/{t}/{lg}.csv" for t in a.temporadas for lg in a.ligas}
    alvos.update(EXTRAS)
    for nome, caminho in alvos.items():
        try:
            n = baixar(BASE + caminho, os.path.join(DIR, nome))
            print(f"{nome}: {n // 1024} KB")
        except Exception as e:  # noqa: BLE001
            print(f"{nome}: falhou ({e})")
        time.sleep(1.0)
    with open(os.path.join(DIR, "BAIXADO_EM.txt"), "w") as f:
        f.write(dt.datetime.now().isoformat(timespec="seconds") + "\n")


if __name__ == "__main__":
    main()
