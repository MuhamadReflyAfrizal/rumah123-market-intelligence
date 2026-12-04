import re
from typing import Any, Dict, Optional


def parse_rumah123_specs(text: str) -> Dict[str, Any]:
    if not text:
        return {
            "landAreaSqm": None,
            "buildingAreaSqm": None,
            "bedrooms": None,
            "bathrooms": None,
            "certificate": None,
        }

    lt_match = re.search(
        r"(?:luas\s*tanah|\bl\.?\s*t\.?\b)\s*:?\s*(\d+(?:[.,]\d+)?)",
        text,
        re.IGNORECASE,
    )
    lb_match = re.search(
        r"(?:luas\s*bangunan|\bl\.?\s*b\.?\b)\s*:?\s*(\d+(?:[.,]\d+)?)",
        text,
        re.IGNORECASE,
    )
    kt_match = re.search(
        r"(?:kamar\s*tidur|\bk\.?\s*t\.?\b)\s*:?\s*(\d+)",
        text,
        re.IGNORECASE,
    )
    km_match = re.search(
        r"(?:kamar\s*mandi|\bk\.?\s*m\.?\b)\s*:?\s*(\d+)",
        text,
        re.IGNORECASE,
    )
    cert_match = re.search(
        r"\b(SHM|HGB|SHSRS|AJB|Girik|Letter\s*C)\b",
        text,
        re.IGNORECASE,
    )

    def to_float(m: Optional[re.Match]) -> Optional[float]:
        if not m:
            return None
        return float(m.group(1).replace(",", "."))

    def to_int(m: Optional[re.Match]) -> Optional[int]:
        if not m:
            return None
        return int(m.group(1))

    return {
        "landAreaSqm": to_float(lt_match),
        "buildingAreaSqm": to_float(lb_match),
        "bedrooms": to_int(kt_match),
        "bathrooms": to_int(km_match),
        "certificate": cert_match.group(1).upper() if cert_match else None,
    }
