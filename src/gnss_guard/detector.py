from .geo import haversine_m
from .models import Detection

def detect_anomalies(fixes, max_speed_mps=100.0, min_satellites=4, max_hdop=5.0):
    """Run explainable baseline checks; thresholds need dataset-specific calibration."""
    ordered = sorted(fixes, key=lambda item: item.timestamp)
    results = []
    previous = None
    for fix in ordered:
        reasons = []
        speed = None
        if previous is not None:
            elapsed = (fix.timestamp - previous.timestamp).total_seconds()
            if elapsed > 0:
                distance = haversine_m(previous.latitude, previous.longitude,
                                       fix.latitude, fix.longitude)
                speed = distance / elapsed
                if speed > max_speed_mps:
                    reasons.append(f"derived_speed_exceeds_{max_speed_mps:g}_mps")
        if fix.satellites is not None and fix.satellites < min_satellites:
            reasons.append(f"satellite_count_below_{min_satellites}")
        if fix.hdop is not None and fix.hdop > max_hdop:
            reasons.append(f"hdop_exceeds_{max_hdop:g}")
        quality_ok = not any(r.startswith(("satellite_count_", "hdop_")) for r in reasons)
        results.append(Detection(fix.timestamp, bool(reasons), tuple(reasons), speed, quality_ok))
        previous = fix
    return results
