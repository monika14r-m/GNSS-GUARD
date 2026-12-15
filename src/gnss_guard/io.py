import csv
from datetime import datetime
from pathlib import Path
from .models import Fix

def _optional_float(value):
    return float(value) if value not in (None, "") else None

def _optional_int(value):
    return int(value) if value not in (None, "") else None

def load_fixes(path):
    """Load GNSS fixes from the documented CSV schema."""
    fixes = []
    with Path(path).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"timestamp", "latitude", "longitude"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing required CSV columns: {sorted(missing)}")
        for line, row in enumerate(reader, start=2):
            try:
                fixes.append(Fix(
                    timestamp=datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00")),
                    latitude=float(row["latitude"]), longitude=float(row["longitude"]),
                    altitude_m=_optional_float(row.get("altitude_m")),
                    speed_mps=_optional_float(row.get("speed_mps")),
                    satellites=_optional_int(row.get("satellites")),
                    hdop=_optional_float(row.get("hdop")),
                ))
            except (TypeError, ValueError) as exc:
                raise ValueError(f"Invalid CSV line {line}: {exc}") from exc
    return fixes
