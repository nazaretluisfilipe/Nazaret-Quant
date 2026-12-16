from __future__ import annotations
import pytest
import numpy as np
from nazaret_quant.research import mde, block_bootstrap_mean

def test_mde_edge_cases():
    val = mde(sigma=0.01, n_effective=100, comparisons=1, alpha=0.05, power=0.8)
    assert isinstance(val, float)
    assert val > 0
    with pytest.raises(ValueError):
        mde(sigma=0.0, n_effective=100)
    with pytest.raises(ValueError):
        mde(sigma=0.01, n_effective=-5)

def test_block_bootstrap_mean_edge_cases():
    data = np.array([0.01, -0.02, 0.015, 0.005, -0.01])
    res = block_bootstrap_mean(data, block_size=2, repetitions=100, seed=42)
    assert "ci95" in res
    assert len(res["ci95"]) == 2
    with pytest.raises(ValueError):
        block_bootstrap_mean(np.array([]), block_size=2)
    with pytest.raises(ValueError):
        block_bootstrap_mean(data, block_size=10)
