from __future__ import annotations
from pathlib import Path
from zipfile import ZipFile
import hashlib

def verify_cotahist_integrity(zip_path: Path, expected_sha256: str | None = None) -> dict:
    if not zip_path.is_file():
        raise FileNotFoundError("Arquivo COTAHIST não encontrado")
    data = zip_path.read_bytes()
    computed = hashlib.sha256(data).hexdigest()
    if expected_sha256 and computed != expected_sha256:
        raise ValueError("Hash SHA-256 divergente do esperado para o arquivo COTAHIST")
    with ZipFile(zip_path) as z:
        txt_files = [n for n in z.namelist() if n.upper().endswith(".TXT")]
        if len(txt_files) != 1:
            raise ValueError("O arquivo ZIP deve conter exatamente um arquivo TXT")
        content = z.read(txt_files[0])
    lines = content.splitlines()
    return {
        "file": zip_path.name,
        "sha256": computed,
        "total_lines": len(lines),
        "immutable": True,
        "status": "VERIFIED_OFFLINE"
    }
