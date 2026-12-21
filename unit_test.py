import pandas as pd
import pytest
from checks import is_er_ip, is_er_lat, is_er_lon, flag_shared_device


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


def make_df(rows):
    df = pd.DataFrame(rows, columns=["customer", "device_id", "usual_device", "timestamp_gmt7"])
    df["timestamp_gmt7"] = pd.to_datetime(df["timestamp_gmt7"])
    return df


@pytest.mark.parametrize("rows, expected", [
    # two customers on a device unusual for both, 10 minutes apart
    ([("Lan", "X", "L1", "2020-09-19 20:30"), ("Thao", "X", "T1", "2020-09-19 20:40")], [True, True]),
    # same as above but 3 days apart (e.g. resold phone)
    ([("Lan", "X", "L1", "2020-09-16 20:30"), ("Thao", "X", "T1", "2020-09-19 20:30")], [False, False]),
    # Lan twice, then Thao 11 minutes after Lan's first use: all flagged
    ([("Lan", "X", "L1", "2020-09-19 20:31"), ("Lan", "X", "L1", "2020-09-19 20:33"), ("Thao", "X", "T1", "2020-09-19 20:42")], [True, True, True]),
    # family: Thao borrows Lan's usual phone -> not flagged
    ([("Lan", "L1", "L1", "2020-09-19 20:30"), ("Thao", "L1", "T1", "2020-09-19 20:40")], [False, False]),
    # one customer using the same device many times
    ([("Lan", "X", "L1", "2020-09-19 20:30"), ("Lan", "X", "L1", "2020-09-19 20:35")], [False, False]),
    # different devices at the same time
    ([("Lan", "X", "L1", "2020-09-19 20:30"), ("Thao", "Y", "T1", "2020-09-19 20:30")], [False, False]),
])
def test_shared_device(rows, expected):
    assert flag_shared_device(make_df(rows)).tolist() == expected


@pytest.mark.parametrize("rows, expected", [
    # real time: the first use cannot know about the later one
    ([("Lan", "X", "L1", "2020-09-19 20:30"), ("Thao", "X", "T1", "2020-09-19 20:40")], [False, True]),
    # Lan, Thao, Lan: Thao and Lan's second use are flagged
    ([("Lan", "X", "L1", "2020-09-19 20:31"), ("Thao", "X", "T1", "2020-09-19 20:42"), ("Lan", "X", "L1", "2020-09-19 20:50")], [False, True, True]),
    # earlier use more than 1 hour before: not flagged
    ([("Lan", "X", "L1", "2020-09-19 18:00"), ("Thao", "X", "T1", "2020-09-19 20:00")], [False, False]),
])
def test_shared_device_realtime(rows, expected):
    assert flag_shared_device(make_df(rows), realtime=True).tolist() == expected
