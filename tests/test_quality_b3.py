from pathlib import Path
from zipfile import ZipFile
import pytest
from nazaret_quant.quality_b3 import verify_cotahist_integrity

def test_verify_cotahist_integrity(tmp_path):
    p = tmp_path / "COTAHIST_TEST.ZIP"
    with ZipFile(p, "w") as z:
        z.writestr("COTAHIST_TEST.TXT", b"00HEADER\n01RECORD\n99FOOTER\n")
    res = verify_cotahist_integrity(p)
    assert res["total_lines"] == 3
    assert res["immutable"] is True
    with pytest.raises(ValueError):
        verify_cotahist_integrity(p, expected_sha256="invalidhash")
