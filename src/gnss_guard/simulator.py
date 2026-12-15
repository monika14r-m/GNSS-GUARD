import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path

def generate_track(scenario, output, points=60):
    """Generate deterministic synthetic tracks for offline detector tests."""
    if scenario not in {"nominal", "position_jump", "poor_quality"}:
        raise ValueError("Unknown scenario.")
    if points < 3:
        raise ValueError("points must be at least 3.")
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    lat0, lon0 = 12.9716, 77.5946
    rows = []
    for i in range(points):
        lat = lat0 + i * 5.0 / 111_000.0
        satellites, hdop = 10, 0.9
        if scenario == "position_jump" and i >= points // 2:
            lat += 0.02
        if scenario == "poor_quality" and i >= points // 2:
            satellites, hdop = 2, 9.5
        rows.append({
            "timestamp": (start + timedelta(seconds=i)).isoformat(),
            "latitude": f"{lat:.8f}", "longitude": f"{lon0:.8f}",
            "altitude_m": "920.0", "speed_mps": "5.0",
            "satellites": satellites, "hdop": hdop,
        })
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return path
