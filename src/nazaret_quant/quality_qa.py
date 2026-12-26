"""Módulo de suporte para qualidade, reconciliação e rastreabilidade B3/dados."""
from __future__ import annotations
import pandas as pd

def reconcile_counts(initial_count: int, valid_count: int, rejected_counts: dict) -> bool:
    """Verifica se a contagem inicial se reconcilia exatamente com as validadas e rejeitadas."""
    total_rejected = sum(rejected_counts.values())
    return (initial_count - valid_count - total_rejected) == 0

def check_immutability(original_df: pd.DataFrame, current_df: pd.DataFrame) -> bool:
    """Garante que dados originais imutáveis não sofreram mutação in-place."""
    return original_df.equals(current_df)
