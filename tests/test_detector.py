from datetime import datetime, timedelta, timezone
from gnss_guard.detector import detect_anomalies
from gnss_guard.models import Fix

def test_large_jump_flagged():
    t = datetime(2026, 1, 1, tzinfo=timezone.utc)
    fixes = [
        Fix(t, 12, 77, satellites=9, hdop=1),
        Fix(t + timedelta(seconds=1), 12.02, 77, satellites=9, hdop=1),
    ]
    result = detect_anomalies(fixes)
    assert result[1].flagged
    assert any("derived_speed_exceeds" in reason for reason in result[1].reasons)

def test_poor_quality_flagged():
    t = datetime(2026, 1, 1, tzinfo=timezone.utc)
    result = detect_anomalies([Fix(t, 12, 77, satellites=2, hdop=9)])[0]
    assert result.flagged and not result.quality_ok
