import pytest
from gnss_guard.nmea import NMEAError, parse_gga

def sentence(payload):
    checksum = 0
    for c in payload:
        checksum ^= ord(c)
    return f"${payload}*{checksum:02X}"

def test_gga_parse():
    fix = parse_gga(sentence("GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,"))
    assert fix.latitude == pytest.approx(48.1173)
    assert fix.longitude == pytest.approx(11.5166667)
    assert fix.satellites == 8

def test_bad_checksum_rejected():
    with pytest.raises(NMEAError, match="Checksum mismatch"):
        parse_gga("$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*00")
