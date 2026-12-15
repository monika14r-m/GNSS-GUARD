from datetime import datetime, timezone
from .models import Fix

class NMEAError(ValueError):
    pass

def _payload(sentence: str) -> str:
    sentence = sentence.strip()
    if not sentence.startswith("$") or "*" not in sentence:
        raise NMEAError("Expected '$...*checksum' NMEA sentence.")
    payload, checksum = sentence[1:].rsplit("*", 1)
    try:
        expected = int(checksum[:2], 16)
    except ValueError as exc:
        raise NMEAError("Invalid checksum encoding.") from exc
    actual = 0
    for char in payload:
        actual ^= ord(char)
    if actual != expected:
        raise NMEAError("Checksum mismatch.")
    return payload

def _coord(value: str, hemisphere: str, degree_digits: int) -> float:
    if not value or hemisphere not in {"N", "S", "E", "W"}:
        raise NMEAError("Missing coordinate or invalid hemisphere.")
    degrees = float(value[:degree_digits])
    minutes = float(value[degree_digits:])
    if not 0 <= minutes < 60:
        raise NMEAError("Coordinate minutes outside valid range.")
    result = degrees + minutes / 60
    if hemisphere in {"S", "W"}:
        result = -result
    limit = 90 if hemisphere in {"N", "S"} else 180
    if abs(result) > limit:
        raise NMEAError("Coordinate outside valid range.")
    return result

def parse_gga(sentence: str, date=None) -> Fix:
    """Parse a checksum-validated GGA sentence into a GNSS fix."""
    fields = _payload(sentence).split(",")
    if not fields[0].endswith("GGA") or len(fields) < 10:
        raise NMEAError("Expected a complete GGA sentence.")
    quality = int(fields[6] or "0")
    if quality == 0:
        raise NMEAError("GGA reports no valid fix.")
    t = fields[1]
    base = (date or datetime.now(timezone.utc)).date()
    sec = float(t[4:])
    whole = int(sec)
    stamp = datetime(base.year, base.month, base.day, int(t[:2]), int(t[2:4]),
                     whole, int(round((sec - whole) * 1_000_000)), tzinfo=timezone.utc)
    return Fix(
        timestamp=stamp,
        latitude=_coord(fields[2], fields[3], 2),
        longitude=_coord(fields[4], fields[5], 3),
        satellites=int(fields[7]) if fields[7] else None,
        hdop=float(fields[8]) if fields[8] else None,
        altitude_m=float(fields[9]) if fields[9] else None,
    )
