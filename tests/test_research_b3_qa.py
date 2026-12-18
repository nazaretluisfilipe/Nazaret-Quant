from pathlib import Path
from zipfile import ZipFile
import pytest

from nazaret_quant.research_b3_qa import validate_b3_layout_rules
from tests.test_b3_cotahist import example


def test_validate_b3_layout_rules_success():
    raw = example(
        market="010",
        symbol="VALE3",
        date="20250102",
        open_=6000,
        high=6100,
        low=5900,
        close=6050,
    )
    res = validate_b3_layout_rules(raw)
    assert res["valid"] is True
    assert res["record"]["symbol"] == "VALE3"
    assert res["record"]["close"] == 60.50


def test_validate_b3_layout_rules_short_line():
    res = validate_b3_layout_rules(b"01SHORT")
    assert res["valid"] is False
    assert "comprimento" in res["error"].lower()


def test_validate_b3_layout_rules_invalid_date():
    raw = example(date="20250231")
    res = validate_b3_layout_rules(raw)
    assert res["valid"] is False
