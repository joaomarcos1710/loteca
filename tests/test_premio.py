"""IR de 30% só no fundo novo: o acumulado entra no fundo do 14 já líquido (1288)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import loteca_model as m


def _ev(acum):
    probs = [[0.5, 0.25, 0.25]] * 14
    mult = [[0.5, 0.25, 0.25]] * 14
    covs = [[0]] * 14
    return m.premio_esperado(probs, mult, covs, 2_000_000, acum, n_sims=20_000, seed=3)


def test_acumulado_entra_liquido():
    base, com = _ev(0.0), _ev(1_000_000.0)
    # o acumulado soma ao E[14] sem novo desconto de IR: a razão deve ser > 1 + 0,7·1M/(0,7·0,385·2M)
    assert com["E_14"] > base["E_14"]
    ganho = com["E_14"] / base["E_14"]
    esperado = (0.55 * 0.70 * 2_000_000 * 0.7 + 1_000_000) / (0.55 * 0.70 * 2_000_000 * 0.7)
    assert abs(ganho - esperado) / esperado < 0.01
