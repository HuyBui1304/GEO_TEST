import pytest
from checks import is_er_ip, is_er_lat, is_er_lon


@pytest.mark.parametrize("ip, expected", [
    ("156.33.241.10", False),
    ("0.0.0.0", False),
    ("255.255.255.255", False),
    ("156.33.341.9", True),
    ("1.2.3", True),
    ("1.2.3.a", True),
])
def test_ip(ip, expected):
    assert is_er_ip(ip) == expected


@pytest.mark.parametrize("lat, expected", [
    (90, False),
    (-90, False),
    (-92.25, True),
    (90.1, True),
])
def test_lat(lat, expected):
    assert is_er_lat(lat) == expected


@pytest.mark.parametrize("lon, expected", [
    (180, False),
    (-180, False),
    (181, True),
    (-181, True),
])
def test_lon(lon, expected):
    assert is_er_lon(lon) == expected
