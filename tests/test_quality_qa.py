from __future__ import annotations
import pandas as pd
import pytest
from nazaret_quant.quality_qa import reconcile_counts, check_immutability

def test_reconcile_counts():
    rejected = {"invalid": 5, "duplicates": 2, "unsupported": 10}
    assert reconcile_counts(100, 83, rejected) is True
    assert reconcile_counts(100, 80, rejected) is False

def test_check_immutability():
    df1 = pd.DataFrame({"a": [1, 2, 3], "b": [4, 5, 6]})
    df2 = df1.copy()
    assert check_immutability(df1, df2) is True
    df2.loc[0, "a"] = 99
    assert check_immutability(df1, df2) is False
