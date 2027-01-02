"""
Painel de agentes em MODO SOMBRA: registra o palpite de cada agente antes dos jogos,
agrega e mede, depois, se o painel bate o mercado. Não altera o cartão.

Por que sombra: agentes LLM não têm backtest honesto (o modelo pode "lembrar" resultados
passados), então só o teste para frente vale. Regra do projeto: nenhuma conclusão antes de
30 concursos, e agentes só entram no cartão se provarem ganho fora da amostra.

Formato do arquivo de cada agente (JSON):
  {"agente": "olheiro",
   "jogos": {"4": {"aj": [-2.0, 1.0, 1.0], "motivo": "...", "fonte": "...", "data": "05/11"}}}
  - aj = ajuste em p.p. para (1, X, 2); soma ~0; no máximo ±7 por resultado.
  - jogo que não aparece = sem ajuste (o agente concorda com o mercado).
  - ajuste diferente de zero exige motivo e fonte (regra do projeto).

Uso:
  python3 scripts/painel.py registrar 1281 agente.json   # grava (recusa se já há resultados)
  python3 scripts/painel.py agregar 1281                 # média em log-odds vs mercado
  python3 scripts/painel.py avaliar                      # Brier de cada agente e da média vs mercado

Base de comparação: colunas mod1/modX/mod2 de dados/jogos.csv (consenso do mercado, sem margem).
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import loteca_model as m  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ_JOGOS = os.path.join(RAIZ, "dados", "jogos.csv")
ARQ_PAINEL = os.path.join(RAIZ, "dados", "painel.csv")
COLS = ["concurso", "jogo", "agente", "aj1", "ajX", "aj2", "p1", "pX", "p2", "motivo", "fonte", "registrado_em"]
LIMITE_PP = 7.0       # limite do projeto por resultado (skill v2, 05/11/2026)
MIN_CONCURSOS = 30    # regra do projeto: nenhuma conclusão antes disso
MEDIA = "MEDIA"       # nome da linha agregada


def _ler(arq):
    if not os.path.exists(arq):
        return []
    with open(arq, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _gravar(arq, linhas):
    os.makedirs(os.path.dirname(arq), exist_ok=True)
    with open(arq, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS)
        w.writeheader()
        w.writerows(linhas)


def base_mercado(concurso):
    """{jogo: [p1, pX, p2]} do cenário base do modelo (mercado sem margem)."""
    out = {}
    for ln in _ler(ARQ_JOGOS):
        if int(ln["concurso"]) == concurso and ln.get("mod1"):
            out[int(ln["jogo"])] = [float(ln["mod1"]), float(ln["modX"]), float(ln["mod2"])]
    return out


def resultados(concurso):
    """{jogo: '1'|'X'|'2'} dos jogos já apurados."""
    return {int(ln["jogo"]): ln["resultado"] for ln in _ler(ARQ_JOGOS)
            if int(ln["concurso"]) == concurso and ln.get("resultado") in ("1", "X", "2")}


def validar_ajuste(jogo, d):
    aj = d.get("aj")
    if not isinstance(aj, (list, tuple)) or len(aj) != 3:
        raise ValueError(f"jogo {jogo}: 'aj' precisa ter 3 valores (1, X, 2)")
    if any(abs(x) > LIMITE_PP for x in aj):
        raise ValueError(f"jogo {jogo}: ajuste acima de ±{LIMITE_PP:g} p.p. ({aj})")
    if abs(sum(aj)) > 0.5:
        raise ValueError(f"jogo {jogo}: o ajuste precisa somar ~0 p.p. (soma {sum(aj):g})")
    if any(abs(x) > 1e-9 for x in aj) and not (d.get("motivo") and d.get("fonte")):
        raise ValueError(f"jogo {jogo}: ajuste diferente de zero exige motivo e fonte")


def registrar(concurso, dados_agente, agora=None):
    """Grava o palpite de um agente. Recusa se o concurso já tem resultados (nada de retroativo)."""
    agente = str(dados_agente.get("agente", "")).strip()
    if not agente or agente == MEDIA:
        raise ValueError("informe o nome do agente (diferente de MEDIA)")
    if resultados(concurso):
        raise ValueError(f"concurso {concurso} já tem resultados: não aceito palpite retroativo")
    base = base_mercado(concurso)
    if not base:
        raise ValueError(f"concurso {concurso} sem probabilidades em dados/jogos.csv (rode loteca_{concurso}.py --registrar)")
    ajustes = dados_agente.get("jogos", {})
    for k, d in ajustes.items():
        if int(k) not in base:
            raise ValueError(f"jogo {k} não existe no concurso {concurso}")
        validar_ajuste(k, d)
    agora = agora or dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes")
    novas = []
    for jogo, p in sorted(base.items()):
        d = ajustes.get(str(jogo)) or ajustes.get(jogo) or {}
        aj = list(d.get("aj") or (0.0, 0.0, 0.0))
        q = m.aplicar_aj(p, aj)
        novas.append({"concurso": concurso, "jogo": jogo, "agente": agente,
                      "aj1": aj[0], "ajX": aj[1], "aj2": aj[2],
                      "p1": round(q[0], 6), "pX": round(q[1], 6), "p2": round(q[2], 6),
                      "motivo": d.get("motivo", ""), "fonte": d.get("fonte", ""), "registrado_em": agora})
    resto = [ln for ln in _ler(ARQ_PAINEL)
             if not (int(ln["concurso"]) == concurso and ln["agente"] == agente)]
    _gravar(ARQ_PAINEL, resto + novas)
    return len(novas)


def media_logodds(listas):
    """Média geométrica normalizada (= média em log-odds) de várias distribuições [p1, pX, p2]."""
    n = len(listas)
    g = [math.exp(sum(math.log(max(p[k], 1e-9)) for p in listas) / n) for k in range(3)]
    s = sum(g)
    return [x / s for x in g]


def probs_por_agente(concurso):
    """{agente: {jogo: [p1, pX, p2]}} dos agentes registrados (sem a média)."""
    out = {}
    for ln in _ler(ARQ_PAINEL):
        if int(ln["concurso"]) == concurso and ln["agente"] != MEDIA:
            out.setdefault(ln["agente"], {})[int(ln["jogo"])] = [float(ln["p1"]), float(ln["pX"]), float(ln["p2"])]
    return out


def agregar(concurso):
    """Média em log-odds dos agentes por jogo. Devolve {jogo: [p1, pX, p2]}."""
    ag = probs_por_agente(concurso)
    if not ag:
        return {}
    jogos = sorted(set().union(*[set(v) for v in ag.values()]))
    return {j: media_logodds([v[j] for v in ag.values() if j in v]) for j in jogos}


def brier_jogo(p, r):
    return sum((p[k] - (1.0 if m.RES[k] == r else 0.0)) ** 2 for k in range(3))


def avaliar():
    """Compara Brier de cada agente e da média com o mercado, no MESMO conjunto de jogos (pareado)."""
    concursos = sorted({int(ln["concurso"]) for ln in _ler(ARQ_PAINEL)})
    por_nome = {}   # nome -> lista de diferenças de Brier (mercado - agente), por jogo
    conc_com_res = set()
    for c in concursos:
        res = resultados(c)
        if not res:
            continue
        conc_com_res.add(c)
        base = base_mercado(c)
        ag = probs_por_agente(c)
        med = agregar(c)
        for nome, probs in list(ag.items()) + [(MEDIA, med)]:
            for j, r in res.items():
                if j in probs and j in base:
                    por_nome.setdefault(nome, []).append(brier_jogo(base[j], r) - brier_jogo(probs[j], r))
    linhas = []
    for nome, d in sorted(por_nome.items()):
        n = len(d)
        mu = sum(d) / n
        var = sum((x - mu) ** 2 for x in d) / (n - 1) if n > 1 else float("nan")
        se = math.sqrt(var / n) if n > 1 else float("nan")
        linhas.append({"agente": nome, "jogos": n, "ganho_brier": mu, "erro_padrao": se,
                       "t": (mu / se) if se and se > 0 else float("nan")})
    return {"concursos": len(conc_com_res), "linhas": linhas}


def _cli():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return
    if a[0] == "registrar" and len(a) == 3:
        with open(a[2], encoding="utf-8") as f:
            n = registrar(int(a[1]), json.load(f))
        print(f"Registrado: {n} jogos do concurso {a[1]} em {ARQ_PAINEL}")
    elif a[0] == "agregar" and len(a) == 2:
        c = int(a[1])
        base, med = base_mercado(c), agregar(c)
        n_ag = len(probs_por_agente(c))
        print(f"Concurso {c}: {n_ag} agente(s) em modo sombra. Mercado x média em log-odds:\n")
        print(f"{'jogo':>4}  {'mercado 1/X/2':<22} {'painel 1/X/2':<22} maior mudança")
        for j in sorted(med):
            b, p = base[j], med[j]
            dif = max(range(3), key=lambda k: abs(p[k] - b[k]))
            print(f"{j:>4}  {'/'.join(f'{100*x:4.1f}' for x in b):<22} {'/'.join(f'{100*x:4.1f}' for x in p):<22} "
                  f"{m.RES[dif]} {100*(p[dif]-b[dif]):+.1f} p.p.")
        print("\nModo sombra: estes números NÃO entram no cartão.")
    elif a[0] == "avaliar":
        r = avaliar()
        print(f"Concursos apurados no painel: {r['concursos']} (mínimo para concluir: {MIN_CONCURSOS})\n")
        if not r["linhas"]:
            print("Ainda não há palpite apurado. Registre antes dos jogos e lance os resultados depois.")
            return
        print("ganho = Brier do mercado − Brier do agente (positivo = o agente foi melhor); pareado, mesmos jogos")
        print(f"{'agente':<16}{'jogos':>6}{'ganho':>10}{'erro pad.':>11}{'t':>7}")
        for ln in r["linhas"]:
            print(f"{ln['agente']:<16}{ln['jogos']:>6}{ln['ganho_brier']:>+10.4f}{ln['erro_padrao']:>11.4f}{ln['t']:>7.2f}")
        if r["concursos"] < MIN_CONCURSOS:
            print(f"\nCom {r['concursos']} concurso(s) isto é ruído. Não tirar conclusão antes de {MIN_CONCURSOS}.")
        else:
            print("\n|t| > 2 sugere diferença real; confirme com o contrato anti-tilt (revisão a cada 10 concursos).")
    else:
        print(__doc__)


if __name__ == "__main__":
    _cli()
