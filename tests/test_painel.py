"""Testes do painel em modo sombra (scripts/painel.py). Rodar: python3 -m unittest discover -s tests -v"""
import csv
import math
import os
import sys
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
import painel  # noqa: E402

COLS_JOGOS = ["concurso", "jogo", "mod1", "modX", "mod2", "resultado"]


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        painel.ARQ_JOGOS = os.path.join(self.tmp.name, "jogos.csv")
        painel.ARQ_PAINEL = os.path.join(self.tmp.name, "painel.csv")
        self.addCleanup(self.tmp.cleanup)

    def jogos(self, linhas):
        with open(painel.ARQ_JOGOS, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=COLS_JOGOS)
            w.writeheader()
            for ln in linhas:
                w.writerow({**{"resultado": ""}, **ln})

    def concurso(self, resultado_jogo2=""):
        self.jogos([
            {"concurso": 1, "jogo": 1, "mod1": 0.5, "modX": 0.25, "mod2": 0.25, "resultado": ""},
            {"concurso": 1, "jogo": 2, "mod1": 0.2, "modX": 0.3, "mod2": 0.5, "resultado": resultado_jogo2},
        ])


class TestRegistro(Base):
    def test_ajuste_vira_probabilidade_e_soma_um(self):
        self.concurso()
        painel.registrar(1, {"agente": "a", "jogos": {"1": {"aj": [-3, 2, 1], "motivo": "m", "fonte": "f"}}})
        p = painel.probs_por_agente(1)["a"]
        self.assertAlmostEqual(p[1][0], 0.47, places=2)
        self.assertAlmostEqual(sum(p[1]), 1.0, places=6)
        self.assertEqual(p[2], [0.2, 0.3, 0.5])  # jogo sem ajuste = mercado

    def test_recusa_acima_de_7pp(self):
        self.concurso()
        with self.assertRaises(ValueError):
            painel.registrar(1, {"agente": "a", "jogos": {"1": {"aj": [-8, 4, 4], "motivo": "m", "fonte": "f"}}})

    def test_recusa_ajuste_sem_motivo_ou_fonte(self):
        self.concurso()
        with self.assertRaises(ValueError):
            painel.registrar(1, {"agente": "a", "jogos": {"1": {"aj": [-2, 1, 1], "motivo": "so motivo"}}})

    def test_recusa_soma_diferente_de_zero(self):
        self.concurso()
        with self.assertRaises(ValueError):
            painel.registrar(1, {"agente": "a", "jogos": {"1": {"aj": [-2, 1, 3], "motivo": "m", "fonte": "f"}}})

    def test_recusa_retroativo(self):
        self.concurso(resultado_jogo2="1")
        with self.assertRaises(ValueError):
            painel.registrar(1, {"agente": "a", "jogos": {}})

    def test_registrar_de_novo_substitui_o_mesmo_agente(self):
        self.concurso()
        painel.registrar(1, {"agente": "a", "jogos": {"1": {"aj": [-3, 2, 1], "motivo": "m", "fonte": "f"}}})
        painel.registrar(1, {"agente": "a", "jogos": {}})
        with open(painel.ARQ_PAINEL, newline="", encoding="utf-8") as f:
            self.assertEqual(len(list(csv.DictReader(f))), 2)  # 2 jogos, 1 agente


class TestAgregacao(Base):
    def test_media_logodds_de_distribuicoes_iguais_e_a_propria(self):
        p = [0.5, 0.3, 0.2]
        for a, b in zip(painel.media_logodds([p, p, p]), p):
            self.assertAlmostEqual(a, b, places=9)

    def test_media_logodds_soma_um_e_fica_entre_os_extremos(self):
        r = painel.media_logodds([[0.6, 0.2, 0.2], [0.4, 0.3, 0.3]])
        self.assertAlmostEqual(sum(r), 1.0, places=9)
        self.assertTrue(0.4 < r[0] < 0.6)


class TestAvaliacao(Base):
    def test_agente_que_acerta_o_ajuste_ganha_do_mercado(self):
        self.concurso()
        # jogo 1 sai '1': o agente tira do 2/X e põe no 1; jogo 2 sem ajuste
        painel.registrar(1, {"agente": "bom", "jogos": {"1": {"aj": [4, -2, -2], "motivo": "m", "fonte": "f"}}})
        painel.registrar(1, {"agente": "ruim", "jogos": {"1": {"aj": [-4, 2, 2], "motivo": "m", "fonte": "f"}}})
        self.jogos([
            {"concurso": 1, "jogo": 1, "mod1": 0.5, "modX": 0.25, "mod2": 0.25, "resultado": "1"},
            {"concurso": 1, "jogo": 2, "mod1": 0.2, "modX": 0.3, "mod2": 0.5, "resultado": "2"},
        ])
        r = painel.avaliar()
        ganho = {ln["agente"]: ln["ganho_brier"] for ln in r["linhas"]}
        self.assertGreater(ganho["bom"], 0)
        self.assertLess(ganho["ruim"], 0)
        self.assertEqual(r["concursos"], 1)
        self.assertIn("MEDIA", ganho)

    def test_brier_de_jogo_conhecido(self):
        # p=(0.5,0.3,0.2), saiu 1: (0.5)^2 + 0.3^2 + 0.2^2 = 0.38
        self.assertAlmostEqual(painel.brier_jogo([0.5, 0.3, 0.2], "1"), 0.38, places=9)
        self.assertTrue(math.isclose(painel.brier_jogo([1, 0, 0], "1"), 0.0))


if __name__ == "__main__":
    unittest.main()
