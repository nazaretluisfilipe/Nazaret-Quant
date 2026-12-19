from pathlib import Path
from zipfile import ZipFile
import pytest
from nazaret_quant.b3_cotahist import inspect_archive
from test_b3_cotahist import example

def test_inspect_archive_max_records_and_errors(tmp_path):
    p = tmp_path / "COTAHIST_A2025.ZIP"
    content = (
        b"00HEADER\n"
        + example(symbol="VALE3", date="20250102") + b"\n"
        + example(symbol="ITUB4", date="20250103") + b"\n"
        + b"99FOOTER\n"
    )
    with ZipFile(p, "w") as z:
        z.writestr("COTAHIST_A2025.TXT", content)
    
    with pytest.raises(ValueError):
        inspect_archive(p, max_records=0)
    
    with pytest.raises(ValueError):
        inspect_archive(p, max_records=-5)
    
    res = inspect_archive(p, max_records=1)
    assert res["counts"]["valid_records"] == 1
    assert res["counts"]["sample_only"] == 1
