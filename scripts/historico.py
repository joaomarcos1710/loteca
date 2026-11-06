"""
scripts/historico.py — baixa o histórico da Loteca da API oficial
da Caixa para dados/historico_loteca.csv (1 linha por jogo; campos do
concurso repetidos nas 14 linhas). Só biblioteca padrão.

Fonte: API pública do portal de loterias da Caixa (endpoint achado via humbhenri/cx_loteria, MIT).
Sem contornar bloqueio: User-Agent honesto, 1,5 s entre pedidos, para em 403/429.

Uso:
  python3 scripts/historico.py                 # incremental: do último salvo até o atual
  python3 scripts/historico.py --de 1200 --ate 1279
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.request

API = "https://servicebus2.caixa.gov.br/portaldeloterias/api/loteca"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(RAIZ, "dados", "historico_loteca.csv")
RAW = os.path.join(RAIZ, "dados", "raw", "loteca")      # JSON bruto por concurso (fora do git)
FALHAS = os.path.join(RAIZ, "dados", "raw", "falhas_historico.txt")
PAUSA = 1.5  # segundos entre requisições (educado; não há limite documentado)
UA = "loteca-analise/1.0 (uso pessoal; historico)"

COLS = [
    "concurso", "data_apuracao", "jogo", "data_jogo", "dia_semana",
    "mandante", "uf_pais_mandante", "visitante", "uf_pais_visitante",
    "gols_mandante", "gols_visitante", "placar", "resultado", "ic_sorteio",
    "ganhadores_14", "rateio_14", "ganhadores_13", "rateio_13",
    "ganhadores_12", "rateio_12",
    "arrecadacao", "acumulado", "acumulado_proximo", "acumulado_final_0_5",
    "acumulado_especial", "estimativa_proximo", "proximo_concurso",
    "data_proximo", "indicador_especial", "numero_final_0_5", "arrecadacao_ausente",
    "resultado_fonte", "observacao",
]


def baixar(concurso: int | None, tentativas: int = 3) -> dict | None:
    """JSON do concurso, ou None se ainda não publicado (Caixa devolve 500/404).
    O bruto é salvo em dados/raw/loteca/<N>.json ANTES de qualquer tratamento;
    se já existir no cache, é lido de lá (não baixa de novo)."""
    if concurso is not None:
        cache = os.path.join(RAW, f"{concurso}.json")
        if os.path.exists(cache):
            with open(cache, encoding="utf-8") as fh:
                return json.load(fh)
    url = API if concurso is None else f"{API}/{concurso}"
    req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": UA})
    for t in range(tentativas):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                bruto = r.read()
            d = json.loads(bruto)
            if concurso is not None or d.get("numero"):
                os.makedirs(RAW, exist_ok=True)
                with open(os.path.join(RAW, f"{concurso or d['numero']}.json"), "wb") as fh:
                    fh.write(bruto)
            return d
        except urllib.error.HTTPError as e:
            if e.code in (404, 500):          # concurso inexistente / não apurado
                return None
            if e.code in (403, 429):          # bloqueio/limite: parar, não insistir
                sys.exit(f"Caixa respondeu {e.code} no concurso {concurso}; parando.")
        except (urllib.error.URLError, TimeoutError):
            pass
        time.sleep(PAUSA * 2 ** (t + 1))      # backoff 3 s, 6 s, 12 s
    raise RuntimeError(f"falha ao baixar concurso {concurso}")


def resultado(g1: int, g2: int) -> str:
    return "1" if g1 > g2 else ("2" if g2 > g1 else "X")


SORTEIO_SINTETICO = {(1, 0): "1", (0, 0): "X", (0, 1): "2"}   # codificação da Caixa para jogo sorteado


def _flags_ignorados() -> set[int]:
    """Concursos com icSorteioResultado comprovadamente errado (config/anomalias_api.csv)."""
    arq = os.path.join(RAIZ, "config", "anomalias_api.csv")
    if not os.path.exists(arq):
        return set()
    with open(arq, newline="", encoding="utf-8") as fh:
        return {int(r["concurso"]) for r in csv.DictReader(fh)
                if r["campo"] == "icSorteioResultado" and r["acao"] == "ignorar_flag"}


FLAGS_IGNORADOS = _flags_ignorados()


def resultado_oficial(concurso: int, j: dict) -> tuple[str, str]:
    """(resultado, fonte). Checa icSorteioResultado ANTES de usar o placar.
    fonte: api | placar | sorteio | placar_flag_ignorado | sorteio_ambiguo (resultado vazio)."""
    if j.get("resultado") in ("1", "X", "2"):
        return j["resultado"], "api"
    g1, g2 = j.get("nuGolEquipeUm"), j.get("nuGolEquipeDois")
    if g1 is None or g2 is None:
        return "", "sem_placar"
    if str(j.get("icSorteioResultado")) in ("1", "True", "true"):
        if concurso in FLAGS_IGNORADOS:
            return resultado(g1, g2), "placar_flag_ignorado"
        if (g1, g2) in SORTEIO_SINTETICO:
            return SORTEIO_SINTETICO[(g1, g2)], "sorteio"
        return "", "sorteio_ambiguo"     # flag=1 com placar não sintético: não adivinhar
    return resultado(g1, g2), "placar"


def linhas(d: dict) -> list[dict]:
    faixa = {r["faixa"]: r for r in d.get("listaRateioPremio") or []}
    f = lambda n, k: (faixa.get(n) or {}).get(k, "")  # noqa: E731
    base = {
        "concurso": d["numero"], "data_apuracao": d["dataApuracao"],
        "ganhadores_14": f(1, "numeroDeGanhadores"), "rateio_14": f(1, "valorPremio"),
        "ganhadores_13": f(2, "numeroDeGanhadores"), "rateio_13": f(2, "valorPremio"),
        "ganhadores_12": f(3, "numeroDeGanhadores"), "rateio_12": f(3, "valorPremio"),
        # Arrecadação ausente (a API devolve 0/None nos concursos antigos): NULL + flag, nunca estimar.
        "arrecadacao": d.get("valorArrecadado") or "",
        "arrecadacao_ausente": int(not d.get("valorArrecadado")),
        "acumulado": int(bool(d.get("acumulado"))),
        "acumulado_proximo": d.get("valorAcumuladoProximoConcurso"),
        "acumulado_final_0_5": d.get("valorAcumuladoConcurso_0_5"),
        "acumulado_especial": d.get("valorAcumuladoConcursoEspecial"),
        "estimativa_proximo": d.get("valorEstimadoProximoConcurso"),
        "proximo_concurso": d.get("numeroConcursoProximo"),
        "data_proximo": d.get("dataProximoConcurso"),
        "indicador_especial": d.get("indicadorConcursoEspecial"),
        "numero_final_0_5": d.get("numeroConcursoFinal_0_5"),
        "observacao": (d.get("observacao") or "").strip(),
    }
    out = []
    for j in sorted(d.get("listaResultadoEquipeEsportiva") or [], key=lambda x: x["nuSequencial"]):
        g1, g2 = j["nuGolEquipeUm"], j["nuGolEquipeDois"]
        res, fonte = resultado_oficial(int(d["numero"]), j)
        out.append({**base,
            "jogo": j["nuSequencial"], "data_jogo": j["dtJogo"], "dia_semana": j["diaSemana"],
            "mandante": j["nomeEquipeUm"].strip(),
            "uf_pais_mandante": j.get("siglaUFUm") or j.get("siglaPaisUm"),
            "visitante": j["nomeEquipeDois"].strip(),
            "uf_pais_visitante": j.get("siglaUFDois") or j.get("siglaPaisDois"),
            "gols_mandante": g1, "gols_visitante": g2, "placar": f"{g1}x{g2}",
            # Jogo cancelado/adiado tem resultado por SORTEIO da Caixa: icSorteioResultado=1
            # (119 casos até o 1279). A Caixa grava o sorteio como placar SINTÉTICO
            # (1x0 = coluna 1, 0x0 = X, 0x1 = coluna 2), então a coluna derivada do placar
            # é o resultado oficial, mas os gols não são reais: filtrar por ic_sorteio em
            # qualquer estatística de gols.
            "resultado": res, "resultado_fonte": fonte,
            "ic_sorteio": j.get("icSorteioResultado"),
        })
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--de", type=int)
    ap.add_argument("--ate", type=int)
    ap.add_argument("--saida", help="CSV de saída (padrão: dados/historico_loteca.csv)")
    a = ap.parse_args()
    global ARQ
    if a.saida:
        ARQ = os.path.abspath(a.saida)

    feitos = set()
    if os.path.exists(ARQ):
        with open(ARQ, newline="", encoding="utf-8") as fh:
            feitos = {int(r["concurso"]) for r in csv.DictReader(fh)}

    ultimo = a.ate or baixar(None)["numero"]
    inicio = a.de or (max(feitos) + 1 if feitos else 1)
    novo = not os.path.exists(ARQ)
    os.makedirs(os.path.dirname(ARQ), exist_ok=True)
    with open(ARQ, "a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLS)
        if novo:
            w.writeheader()
        for c in range(inicio, ultimo + 1):
            if c in feitos:
                continue
            try:
                d = baixar(c)
            except Exception as e:  # noqa: BLE001 — registra e segue
                os.makedirs(os.path.dirname(FALHAS), exist_ok=True)
                with open(FALHAS, "a", encoding="utf-8") as ff:
                    ff.write(f"{c}\t{e}\n")
                print(f"{c}: FALHA ({e})"); continue
            if d is None:
                print(f"{c}: não publicado"); continue
            ls = linhas(d)
            if len(ls) != 14:
                print(f"{c}: aviso — {len(ls)} jogos")
            w.writerows(ls); fh.flush()
            print(f"{c}: ok ({d['dataApuracao']})")
            time.sleep(PAUSA)


if __name__ == "__main__":
    main()
