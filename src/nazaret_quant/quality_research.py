from __future__ import annotations
import math
import numpy as np
from scipy.stats import norm

def validate_mde_inputs(sigma: float, n_effective: float, comparisons: int, alpha: float, power: float) -> None:
    if not math.isfinite(sigma) or sigma <= 0:
        raise ValueError("Desvio padrão não finito ou não positivo")
    if not math.isfinite(n_effective) or n_effective <= 0:
        raise ValueError("Amostra efetiva não finita ou não positiva")
    if not isinstance(comparisons, int) or comparisons < 1:
        raise ValueError("Número de comparações deve ser inteiro positivo")
    if not (0 < alpha < 1):
        raise ValueError("Alpha deve estar entre 0 e 1")
    if not (0 < power < 1):
        raise ValueError("Poder estatístico deve estar entre 0 e 1")

def conservative_block_bootstrap_summary(values: list[float] | np.ndarray, block_size: int = 5, repetitions: int = 2000, seed: int = 20261030) -> dict:
    x = np.asarray(values, dtype=float)
    if x.ndim != 1 or len(x) == 0:
        raise ValueError("Array deve ser unidimensional e não vazio")
    if not np.isfinite(x).all():
        raise ValueError("Valores não finitos detectados no bootstrap")
    if not (1 <= block_size <= len(x)):
        raise ValueError("Tamanho de bloco inválido")
    if repetitions < 100:
        raise ValueError("Número de repetições insuficiente")
    
    rng = np.random.default_rng(seed)
    means = []
    n = len(x)
    starts = np.arange(n - block_size + 1)
    num_blocks = math.ceil(n / block_size)
    
    for _ in range(repetitions):
        chosen = rng.choice(starts, size=num_blocks)
        sampled = np.concatenate([x[k:k+block_size] for k in chosen])[:n]
        means.append(sampled.mean())
        
    return {
        "mean": float(x.mean()),
        "ci95": [float(v) for v in np.quantile(means, [0.025, 0.975])],
        "n_periods": n,
        "block_size": block_size,
        "repetitions": repetitions,
        "status": "CONSERVATIVE_EXPLORATORY_ONLY"
    }
