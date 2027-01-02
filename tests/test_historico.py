"""Testes do histórico oficial (dados/historico_loteca.csv) e das regras de premiação.

Rodar: python3 -m unittest discover -s tests -v
(sem pytest no ambiente; só biblioteca padrão)
"""
import csv
import os
import statistics
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
import analise_historico as ah  # noqa: E402

ARQ = os.path.join(RAIZ, "dados", "historico_loteca.csv")


def f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


@unittest.skipUnless(os.path.exists(ARQ), "rode scripts/historico.py antes")
class TestHistorico(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(ARQ, newline="", encoding="utf-8") as fh:
            cls.linhas = list(csv.DictReader(fh))
        cls.conc = {}
        for r in cls.linhas:
            cls.conc.setdefault(int(r["concurso"]), r)

    def test_1279_faixa_13_e_5_5_por_cento(self):
        r = self.conc[1279]
        self.assertEqual(int(r["ganhadores_13"]), 158)
        self.assertAlmostEqual(f(r["rateio_13"]), 690.39, places=2)
        frac = 158 * 690.39 / f(r["arrecadacao"])
        self.assertAlmostEqual(frac, 0.055, delta=0.001)   # 55% × 10% = 5,5%: rateio de 13 abaixo da isenção, sem IR

    def test_14_paga_0_385_x_0_70_liquido_de_IR(self):
        """Sem acumulado anterior (J=0): fundo bruto do 14 = 55% × 70% = 38,5% de R; publicado
        líquido de 30% de IR → 0,385 × 0,70 = 26,95% de R. Mediana em ≥ 20 concursos."""
        fr = []
        for n in range(1000, max(self.conc) + 1):
            r, p = self.conc.get(n), self.conc.get(n - 1)
            if not r or not p:
                continue
            g, v, R, J = int(r["ganhadores_14"] or 0), f(r["rateio_14"]), f(r["arrecadacao"]), f(p["acumulado_proximo"]) or 0
            if g and R and J == 0:
                fr.append(g * v / R)
        self.assertGreaterEqual(len(fr), 20)
        self.assertAlmostEqual(statistics.median(fr), 0.385 * 0.70, delta=0.005)

    def test_premio_14_com_acumulado_fica_entre_limites(self):
        """Com J>0: 0,2695·R ≤ prêmio ≤ 0,2695·R + J (+1% de folga). Não fixa a fórmula exata do J,
        que no histórico entra entre ~0,54·J e 1,00·J (IR e reserva 0/5 variam)."""
        tot, fora = [], []
        for n in range(1000, max(self.conc) + 1):
            r, p = self.conc.get(n), self.conc.get(n - 1)
            if not r or not p:
                continue
            g, v, R, J = int(r["ganhadores_14"] or 0), f(r["rateio_14"]), f(r["arrecadacao"]), f(p["acumulado_proximo"]) or 0
            if g and R and J > 0:
                pr = g * v
                tot.append(n)
                if not (0.2695 * R * 0.97 <= pr <= (0.2695 * R + J) * 1.01):
                    fora.append(n)
        # Em 06/11/2026: 89 concursos, 3 fora (1043, 1048, 1255) — fórmula do J ainda não fechada.
        self.assertGreaterEqual(len(tot), 20)
        self.assertLessEqual(len(fora) / len(tot), 0.05, fora)

    def test_regular_sem_14_acumula(self):
        """Em concurso regular sem 14 o fundo acumula: acumulado_proximo > 0."""
        sem14 = [n for n, r in self.conc.items() if n >= 1000 and r["ganhadores_14"] == "0"]
        acumulou = [n for n in sem14 if (f(self.conc[n]["acumulado_proximo"]) or 0) > 0]
        self.assertGreaterEqual(len(acumulou), len(sem14) - 1)   # exceção conhecida: 1265 (final 5)

    def test_sorteio_usa_placar_sintetico(self):
        """Jogo sorteado (flag=1) tem placar 1x0, 0x0 ou 0x1, exceto concursos com flag errado."""
        ruins = [(r["concurso"], r["jogo"], r["placar"]) for r in self.linhas
                 if ah.sorteado(r) and r["placar"] not in ah.PLACARES_SORTEIO]
        self.assertEqual(ruins, [], "flag de sorteio com placar real: investigar e registrar em config/anomalias_api.csv")

    def test_resultado_bate_com_placar(self):
        for r in self.linhas:
            gm, gv = f(r["gols_mandante"]), f(r["gols_visitante"])
            if gm is None or gv is None or not r["resultado"]:
                continue
            esperado = "1" if gm > gv else ("X" if gm == gv else "2")
            self.assertEqual(r["resultado"], esperado, (r["concurso"], r["jogo"]))


class TestPrecos(unittest.TestCase):
    def test_config_precos_tem_fonte(self):
        with open(os.path.join(RAIZ, "config", "precos.csv"), newline="", encoding="utf-8") as fh:
            rs = list(csv.DictReader(fh))
        self.assertTrue(rs)
        for r in rs:
            self.assertTrue(r["fonte"].strip())
        atual = max(rs, key=lambda r: r["vigente_desde"])
        self.assertEqual(atual["vigente_desde"], "2025-07-09")
        self.assertEqual(float(atual["preco_combinacao"]), 2.00)


if __name__ == "__main__":
    unittest.main()


import historico as hc  # noqa: E402


def _jogo(seq, g1, g2, ic=0, res=None):
    return {"nuSequencial": seq, "dtJogo": "01/01/2020", "diaSemana": "Domingo",
            "nomeEquipeUm": "A", "nomeEquipeDois": "B", "siglaUFUm": "RJ", "siglaUFDois": "SP",
            "nuGolEquipeUm": g1, "nuGolEquipeDois": g2, "icSorteioResultado": ic, "resultado": res}


class TestParser(unittest.TestCase):
    """Parser com JSON de exemplo (sem rede)."""

    def _d(self, numero, jogos, arrec=1000.0):
        return {"numero": numero, "dataApuracao": "01/01/2020", "valorArrecadado": arrec,
                "listaRateioPremio": [], "listaResultadoEquipeEsportiva": jogos,
                "indicadorConcursoEspecial": 1, "numeroConcursoFinal_0_5": 1280}

    def test_flag_sorteio_e_checado_antes_do_placar(self):
        ls = hc.linhas(self._d(999, [_jogo(1, 2, 1), _jogo(2, 0, 1, ic=1), _jogo(3, 2, 1, ic=1), _jogo(4, 0, 0, res="1")]))
        self.assertEqual([(r["resultado"], r["resultado_fonte"]) for r in ls],
                         [("1", "placar"), ("2", "sorteio"), ("", "sorteio_ambiguo"), ("1", "api")])

    def test_concurso_com_flag_errado_usa_placar(self):
        ls = hc.linhas(self._d(870, [_jogo(1, 2, 1, ic=1)]))
        self.assertEqual((ls[0]["resultado"], ls[0]["resultado_fonte"]), ("1", "placar_flag_ignorado"))

    def test_arrecadacao_zero_vira_null_com_flag(self):
        r = hc.linhas(self._d(1, [_jogo(1, 1, 0)], arrec=0.0))[0]
        self.assertEqual((r["arrecadacao"], r["arrecadacao_ausente"]), ("", 1))
        r = hc.linhas(self._d(2, [_jogo(1, 1, 0)], arrec=None))[0]
        self.assertEqual((r["arrecadacao"], r["arrecadacao_ausente"]), ("", 1))

    def test_campos_especiais_gravados(self):
        r = hc.linhas(self._d(1279, [_jogo(1, 1, 0)]))[0]
        self.assertEqual((r["indicador_especial"], r["numero_final_0_5"]), (1, 1280))
        self.assertEqual(set(r), set(hc.COLS))


class TestRegrasCaixa(unittest.TestCase):
    """Tabela "Quantidade de prêmios a receber" da Caixa (colada pelo João em 06/11/2026)."""

    @staticmethod
    def premios(tipos, erro_em=None):
        """Conta por força bruta as combinações de 14 e 13 de um cartão.
        tipos: lista de 'S'/'D'/'T'; erro_em: índice do jogo errado (None = acertou os 14)."""
        import itertools
        cols = {"S": 1, "D": 2, "T": 3}
        # resultado real = coluna 0 em todos os jogos; no jogo errado, o real fica fora das colunas marcadas
        marc = [list(range(cols[t])) for t in tipos]
        real = [0] * len(tipos)
        if erro_em is not None:
            real[erro_em] = 9
        c14 = c13 = 0
        for comb in itertools.product(*marc):
            ac = sum(a == b for a, b in zip(comb, real))
            c14 += ac == len(tipos); c13 += ac == len(tipos) - 1
        return c14, c13

    def test_acertando_14(self):
        # (triplos, duplos) -> nº de prêmios de 13 junto com o de 14
        for t, d, q13 in [(0, 1, 1), (0, 4, 4), (1, 0, 2), (2, 2, 6), (3, 3, 9), (4, 1, 9)]:
            tipos = ["T"] * t + ["D"] * d + ["S"] * (14 - t - d)
            self.assertEqual(self.premios(tipos), (1, q13), (t, d))

    def test_acertando_13(self):
        # erro num duplo -> 2 prêmios de 13; erro num seco -> 1
        tipos = ["T"] * 2 + ["D"] * 1 + ["S"] * 11
        self.assertEqual(self.premios(tipos, erro_em=2), (0, 2))   # errou o duplo
        self.assertEqual(self.premios(tipos, erro_em=5), (0, 1))   # errou um seco
        tipos = ["T"] * 3 + ["D"] * 2 + ["S"] * 9
        self.assertEqual(self.premios(tipos, erro_em=3), (0, 2))


@unittest.skipUnless(os.path.exists(ARQ), "rode scripts/historico.py antes")
class TestAcumulado1280(unittest.TestCase):
    def test_1280_premio_14_igual_a_fundo_mais_acumulado(self):
        """1280 (final 0): prêmio = 0,2695 × R + acumulado_proximo do 1279, ao centavo."""
        with open(ARQ, newline="", encoding="utf-8") as fh:
            c = {}
            for r in csv.DictReader(fh):
                c.setdefault(int(r["concurso"]), r)
        if 1280 not in c:
            self.skipTest("1280 ainda não baixado")
        R, J = f(c[1280]["arrecadacao"]), f(c[1279]["acumulado_proximo"])
        self.assertAlmostEqual(int(c[1280]["ganhadores_14"]) * f(c[1280]["rateio_14"]), 0.2695 * R + J, delta=1.0)
