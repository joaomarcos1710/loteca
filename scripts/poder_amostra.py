"""Quantos concursos são necessários para detectar um ganho de log loss?

Mede, em vez de chutar, o desvio-padrão da diferença PAREADA de log loss entre
duas previsões no mesmo jogo, e o efeito de agrupar os jogos em concursos de 14.

Dados: football-data.co.uk em dados/fd/ (uso pessoal e de pesquisa; fora do git)
e o nosso banco dados/jogos.csv (mercado x multidão).

Uso: python3 scripts/poder_amostra.py
"""
import csv, glob, math, os, statistics as st

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Z = 1.96 + 0.84  # bilateral 5%, poder 80%


def odd(x):
    try:
        v = float(x)
        return v if v > 1.0 else None
    except (TypeError, ValueError):
        return None


def prob(o):
    """Probabilidades sem margem (normalização proporcional)."""
    inv = [1 / x for x in o]
    s = sum(inv)
    return [x / s for x in inv]


def ll(p, k):
    return -math.log(max(p[k], 1e-9))


def pares_fd():
    """Lista de dicts {fonte: log loss} por jogo, em ordem de arquivo/data."""
    fontes = {
        "pinnacle": ("PSH", "PSD", "PSA"),
        "pinnacle_fech": ("PSCH", "PSCD", "PSCA"),
        "bet365": ("B365H", "B365D", "B365A"),
        "media": ("AvgH", "AvgD", "AvgA"),
        "media_antiga": ("BbAvH", "BbAvD", "BbAvA"),
    }
    out = []
    for arq in sorted(glob.glob(os.path.join(RAIZ, "dados", "fd", "*.csv"))):
        with open(arq, newline="", encoding="utf-8-sig", errors="ignore") as fh:
            for r in csv.DictReader(fh):
                res = r.get("FTR") or r.get("Res")
                if res not in ("H", "D", "A"):
                    continue
                k = "HDA".index(res)
                linha = {}
                for nome, cols in fontes.items():
                    o = [odd(r.get(c)) for c in cols]
                    if None not in o:
                        linha[nome] = ll(prob(o), k)
                if "media" not in linha and "media_antiga" in linha:
                    linha["media"] = linha["media_antiga"]
                out.append(linha)
    return out


def resumo(nome, d, base):
    """d = diferenças pareadas (a − b) por jogo, na ordem original."""
    n = len(d)
    if n < 28:
        print(f"{nome}: só {n} jogos, sem conta.")
        return
    m, sd = st.mean(d), st.pstdev(d)
    # Efeito do agrupamento: blocos de 14 jogos seguidos = "concursos"
    blocos = [st.mean(d[i:i + 14]) for i in range(0, n - 13, 14)]
    deff = st.pvariance(blocos) / (sd ** 2 / 14) if sd else float("nan")
    print(f"\n{nome}  (n = {n} jogos)")
    print(f"  diferença média de log loss: {m:+.4f}  (t = {m / (sd / math.sqrt(n)):+.1f})")
    print(f"  desvio-padrão da diferença por jogo: {sd:.3f}")
    print(f"  efeito do agrupamento em concursos (1 = nenhum): {deff:.2f}")
    for ganho in (0.01, 0.02, 0.05):
        delta = ganho * base
        jogos = (Z * sd / delta) ** 2 * max(deff, 1.0)
        print(f"  para detectar {ganho:.0%} de ganho ({delta:.4f}): {jogos:,.0f} jogos ≈ {jogos / 14:,.0f} concursos")


def main():
    js = pares_fd()
    if not any("media" in x for x in js):
        print("Sem dados do football-data em dados/fd/ (ficam fora do git). Rode scripts/dados_fd.py antes.")
        return
    base = st.mean(x["media"] for x in js if "media" in x)
    print(f"Jogos europeus: {len(js)} · log loss médio do mercado (média das casas): {base:.3f}")

    def dif(a, b):
        return [x[a] - x[b] for x in js if a in x and b in x]

    resumo("bet365 − Pinnacle (positivo = Pinnacle melhor)", dif("bet365", "pinnacle"), base)
    resumo("média das casas − Pinnacle", dif("media", "pinnacle"), base)
    resumo("Pinnacle antes − Pinnacle no fechamento", dif("pinnacle", "pinnacle_fech"), base)

    # Nosso banco: multidão − mercado
    d = []
    with open(os.path.join(RAIZ, "dados", "jogos.csv"), newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["resultado"] not in ("1", "X", "2"):
                continue
            try:
                pm = [float(r[c]) for c in ("mkt1", "mktX", "mkt2")]
                pu = [float(r[c]) / 100 for c in ("multidao1", "multidaoX", "multidao2")]
            except ValueError:
                continue
            k = "1X2".index(r["resultado"])
            s = sum(pu)
            d.append(ll([x / s for x in pu], k) - ll(pm, k))
    resumo("NOSSO BANCO: multidão − mercado (positivo = mercado melhor)", d, base)


if __name__ == "__main__":
    main()
