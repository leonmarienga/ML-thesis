"""Exact, outcome-selected positive measurement witness, not forecast testing."""
import gzip, hashlib, json
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

b = gzip.decompress(Path(__file__).with_name("control.json.gz").read_bytes())
assert hashlib.sha256(b).hexdigest() == "9ea2c0b76aed317d67730eedea210cdff4bc820c649efc8835fbe4375f2e8ebc"
d = json.loads(b)
assert d["numberReturned"] == len(d["features"]) == 145 and not any(x["rel"] == "next" for x in d["links"])
data = {}
for row in d["features"]:
    p = row["properties"]
    assert (p["monitoring_location_id"], p["parameter_code"], p["statistic_id"], p["unit_of_measure"],
            p["approval_status"], p["qualifier"], p["time_series_id"]) == (
        "USGS-11456000", "00065", "00011", "ft", "Approved", None, "ff7f21286d3642fe9c4079bbb14c837d")
    t = datetime.fromisoformat(p["time"])
    assert t not in data
    data[t] = Decimal(p["value"])
a = datetime.fromisoformat("2023-01-09T00:00:00+00:00")
series = [(a + timedelta(minutes=15*i), data[a + timedelta(minutes=15*i)]) for i in range(145)]
peak = max(data.values())
print("n=145 peak_ft="+str(peak))
for q in (16, 18):
    i = next((i for i, (_, v) in enumerate(series) if v >= q), None)
    if i is None:
        print(f"{q} ft: no sampled exceedance")
    elif i == 0:
        print(f"{q} ft: left-censored at {series[0][0].isoformat()} with {series[0][1]} ft")
    else:
        lo, hi = series[i-1], series[i]
        print(f"{q} ft: {lo[0].isoformat()} {lo[1]} ft -> {hi[0].isoformat()} {hi[1]} ft")
