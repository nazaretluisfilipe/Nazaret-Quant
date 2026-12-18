from __future__ import annotations

from nazaret_quant.b3_cotahist import parse_quote


def validate_b3_layout_rules(raw: bytes) -> dict:
    """Validação estrita e conservadora de registros COTAHIST antes de ingestão ou relatórios."""
    if len(raw) < 245:
        return {"valid": False, "error": "Registro abaixo do comprimento mínimo de 245"}
    try:
        parsed = parse_quote(raw)
        if parsed is None:
            return {
                "valid": False,
                "error": "Registro ignorado ou mercado não suportado",
            }
        return {"valid": True, "record": parsed}
    except (ValueError, UnicodeError) as exc:
        return {"valid": False, "error": str(exc)}
