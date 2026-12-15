from gnss_guard.geo import haversine_m

def test_zero_distance():
    assert haversine_m(12, 77, 12, 77) == 0

def test_one_degree_longitude_is_about_111_km():
    assert 111_000 < haversine_m(0, 0, 0, 1) < 112_000
