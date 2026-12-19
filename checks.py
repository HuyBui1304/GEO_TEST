def is_er_ip(ip):
    parts = ip.split(".")
    if len(parts) != 4:
        return True
    for p in parts:
        if not p.isdigit() or int(p) > 255:
            return True
    return False


def is_er_lat(lat):
    return lat > 90 or lat < -90


def is_er_lon(lon):
    return lon > 180 or lon < -180
