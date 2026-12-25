from pathlib import Path
from zipfile import ZipFile
import pytest
from nazaret_quant.b3_cotahist import inspect_archive
from tests.test_b3_cotahist import example

def test_b3_qa_deterministic_edge_cases(tmp_path):
    p = tmp_path / "COTAHIST_A2025.ZIP"
    content = (
        b"00HEADER\n"
        + example(symbol="VALE3", date="20250102", open_=1000, high=1050, low=980, close=1020) + b"\n"
        + example(symbol="VALE3", date="20250102", open_=1000, high=1050, low=980, close=1020) + b"\n"
        + example(symbol="VALE3", date="20250103", open_=1020, high=1010, low=950, close=960) + b"\n"
        + b"99FOOTER\n"
    )
    with ZipFile(p, "w") as z:
        z.writestr("COTAHIST_A2025.TXT", content)
    report = inspect_archive(p)
    assert report["counts"]["valid_records"] == 1
    assert report["counts"]["duplicate_records"] == 1
    assert report["counts"]["invalid_records"] == 1
