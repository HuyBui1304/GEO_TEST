import pandas as pd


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


def flag_shared_device(df, window_hours=1, realtime=False):
    """True if a device that is unusual for this customer is also used by
    a different customer, for whom it is unusual too, within window_hours.
    realtime=False: look before and after this transaction (retrospective review).
    realtime=True: look only before it (what the system knows when it happens).
    df needs: customer, device_id, usual_device, timestamp_gmt7."""
    d = df[["customer", "device_id", "usual_device", "timestamp_gmt7"]].reset_index()
    pairs = d.merge(d, on="device_id", suffixes=("", "_other"))
    window = pd.Timedelta(hours=window_hours)
    gap = pairs["timestamp_gmt7"] - pairs["timestamp_gmt7_other"]
    if realtime:
        close = (gap >= pd.Timedelta(0)) & (gap <= window)
    else:
        close = gap.abs() <= window
    other_customer = pairs["customer"] != pairs["customer_other"]
    unusual_for_both = (pairs["device_id"] != pairs["usual_device"]) & (pairs["device_id"] != pairs["usual_device_other"])
    flagged_index = pairs.loc[close & other_customer & unusual_for_both, "index"].unique()
    return pd.Series(df.index.isin(flagged_index), index=df.index)
