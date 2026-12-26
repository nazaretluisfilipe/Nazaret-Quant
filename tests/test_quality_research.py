import pytest
import numpy as np
from nazaret_quant.quality_research import validate_mde_inputs, conservative_block_bootstrap_summary

def test_validate_mde_inputs_valid():
    validate_mde_inputs(sigma=1.0, n_effective=100.0, comparisons=1, alpha=0.05, power=0.8)

@pytest.mark.parametrize("sigma,n_eff,comp,alpha,pow_val", [
    (0.0, 100.0, 1, 0.05, 0.8),
    (-1.0, 100.0, 1, 0.05, 0.8),
    (1.0, 0.0, 1, 0.05, 0.8),
    (1.0, 100.0, 0, 0.05, 0.8),
    (1.0, 100.0, 1, 1.5, 0.8),
    (1.0, 100.0, 1, 0.05, 1.2),
])
def test_validate_mde_inputs_invalid(sigma, n_eff, comp, alpha, pow_val):
    with pytest.raises(ValueError):
        validate_mde_inputs(sigma, n_eff, comp, alpha, pow_val)

def test_conservative_block_bootstrap_summary():
    data = [0.01, -0.02, 0.015, 0.005, -0.001, 0.008, 0.002, -0.004]
    res = conservative_block_bootstrap_summary(data, block_size=2, repetitions=200, seed=42)
    assert "mean" in res
    assert "ci95" in res
    assert len(res["ci95"]) == 2
    assert res["n_periods"] == len(data)

def test_conservative_block_bootstrap_summary_errors():
    with pytest.raises(ValueError):
        conservative_block_bootstrap_summary([], block_size=2, repetitions=200)
    with pytest.raises(ValueError):
        conservative_block_bootstrap_summary([1.0, float('nan'), 3.0], block_size=2, repetitions=200)
    with pytest.raises(ValueError):
        conservative_block_bootstrap_summary([1.0, 2.0], block_size=5, repetitions=200)
