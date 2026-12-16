"""Testes do núcleo do modelo (scripts/loteca_model.py). Rodar: python3 -m pytest -q tests"""
import os
import sys
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "scripts"))
import loteca_model as m  # noqa: E402


class TestMultidao(unittest.TestCase):
    def test_enquete_ausente_vira_none(self):
        # loteca_<N>.py sem ENQUETES grava ("", "", "") nos 14 jogos (ex.: 1289)
        self.assertIsNone(m.multidao_em_fracao({j: ("", "", "") for j in range(1, 15)}))
        self.assertIsNone(m.multidao_em_fracao({}))
        self.assertIsNone(m.multidao_em_fracao(None))

    def test_enquete_incompleta_vira_none(self):
        self.assertIsNone(m.multidao_em_fracao({j: (50.0, 30.0, 20.0) for j in range(1, 14)}))

    def test_enquete_completa_em_fracao(self):
        out = m.multidao_em_fracao({j: (50.0, 30.0, 20.0) for j in range(1, 15)})
        self.assertEqual(len(out), 14)
        self.assertAlmostEqual(sum(out[0]), 1.0)


class TestMetricasCartao(unittest.TestCase):
    """Regras de combinações de 13 da tabela da Caixa."""

    def setUp(self):
        self.p = [[0.5, 0.3, 0.2]] * 14

    def test_p14_e_custo(self):
        covs = [(0, 1)] * 2 + [(0, 1, 2)] + [(0,)] * 11      # 2D + 1T
        r = m.metricas_cartao(self.p, covs)
        self.assertAlmostEqual(r["P14"], 0.8 ** 2 * 1.0 * 0.5 ** 11)
        self.assertEqual(m.combinacoes(covs), 12)

    def test_seco_nao_gera_13_extra_quando_acerta_14(self):
        covs = [(0,)] * 14
        r = m.metricas_cartao(self.p, covs)
        # tudo seco: E13 = P(13 exato) (cada erro num seco gera 1 combinação de 13)
        self.assertAlmostEqual(r["E13"], r["P13"])

    def test_estruturas_da_tabela(self):
        self.assertTrue(m.estrutura_valida(5, 3))
        self.assertFalse(m.estrutura_valida(6, 3))
        self.assertFalse(m.estrutura_valida(0, 0))


class TestShin(unittest.TestCase):
    def test_soma_um_e_ordem(self):
        p = m.shin([1.9, 3.6, 4.2])
        self.assertAlmostEqual(sum(p), 1.0, places=9)
        self.assertTrue(p[0] > p[1] > p[2])


if __name__ == "__main__":
    unittest.main()
