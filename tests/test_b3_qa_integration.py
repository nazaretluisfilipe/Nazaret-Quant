from pathlib import Path
from zipfile import ZipFile
import pytest
from nazaret_quant.b3_cotahist import inspect_archive

def test_inspect_archive_multiple_txt_error(tmp_path):
    p = tmp_path / "COTAHIST_A2025.ZIP"
    with ZipFile(p, "w") as z:
        z.writestr("A.TXT", b"foo")
        z.writestr("B.TXT", b"bar")
    with pytest.raises(ValueError, match="ZIP deve conter exatamente um TXT COTAHIST"):
        inspect_archive(p)
