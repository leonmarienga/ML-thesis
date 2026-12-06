"""Pinned retrospective stage-timing witness; no network."""
import csv, gzip, hashlib, io, json, sys
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

def pinned(path, digest):
    b = path.read_bytes()
    if hashlib.sha256(b).hexdigest() != digest:
        raise ValueError(f"incorrect input: {path.name}")
    return b

here = Path(__file__).resolve().parent
prior = Path(sys.argv[1])
obs_raw = gzip.decompress((here / "usgs.json.gz").read_bytes())
if hashlib.sha256(obs_raw).hexdigest() != "209b2ca4ee777a718db53b92aab969b12c620da5c91a2678c900ec11a060c349":
    raise ValueError("incorrect observation archive")
raw = json.loads(obs_raw)
obs = {}
assert raw["numberReturned"] == len(raw["features"]) == 153
assert not any(l["rel"] == "next" for l in raw["links"])
for row in raw["features"]:
    p = row["properties"]
    assert (p["monitoring_location_id"], p["parameter_code"], p["statistic_id"], p["unit_of_measure"],
            p["approval_status"], p["qualifier"], p["time_series_id"]) == (
        "USGS-11456000", "00065", "00011", "ft", "Approved", None, "ff7f21286d3642fe9c4079bbb14c837d")
    t = datetime.fromisoformat(p["time"])
    assert t not in obs and t.minute % 15 == 0 and t.second == 0
    obs[t] = Decimal(p["value"])
assert max(obs) - min(obs) == timedelta(minutes=15 * 152)
receipt = json.loads(pinned(prior / "receipt.json", "4c7dc7987ed08e3699482f692ce550489fff638ee8888ddb04866d8c6d6d7f19"))
fc = gzip.decompress(pinned(prior / "values.csv.gz", "739233bf1fdb5a9c20da52bbfb0839c22671a0c62d094f0cf22c32c8c9d55fc1"))
assert hashlib.sha256(fc).hexdigest() == receipt["decoded_csv_sha256"]
forecast = {}
for r in csv.DictReader(io.StringIO(fc.decode())):
    t = datetime.fromisoformat(r["stage_valid_utc"])
    seq = forecast.setdefault(r["bulletin_id_minute_utc"], {})
    assert t not in seq and t.minute == t.second == 0
    seq[t] = Decimal(r["stage_ft"])
assert len(forecast) == 5 and sum(map(len, forecast.values())) == 545

def window(rows, t0, h, step, threshold):
    until = t0 + timedelta(hours=h)
    seq = sorted((t, v) for t, v in rows.items() if t0 < t <= until)
    expected = [t0 + timedelta(minutes=m) for m in range(1, 60*h + 1) if (t0.minute + m) % step == 0]
    full = [t for t, _ in seq] == expected
    first = next((i for i, (_, v) in enumerate(seq) if v >= threshold), None)
    if first is None:
        return len(seq), "below" if full else "unknown", "", "", "", "", "", max((v for _, v in seq), default="")
    t, v = seq[first]
    prev_t, prev_v = seq[first-1] if first else (None, "")
    return (len(seq), "incomplete_positive" if not full else "crossing" if first else "left_censored",
            t.isoformat(), v, (t - t0) // timedelta(minutes=1), prev_t.isoformat() if prev_t else "", prev_v, max(v for _, v in seq))

wr = csv.writer(sys.stdout, lineterminator="\n")
cols = ("count", "status", "first_at_or_above_utc", "first_ft", "elapsed_minutes", "previous_utc", "previous_ft", "maximum_ft")
wr.writerow(("bulletin", "heading_utc", "horizon_hours", "reference_ft", *(x+"_"+y for x in ("fc","obs") for y in cols)))
for r in receipt["records"]:
    b = datetime.fromisoformat(r["bulletin_display_utc"]).strftime("%Y%m%d%H%M")
    t0 = datetime.fromisoformat(r["wmo_heading_utc"])
    seq = forecast[b]
    assert len(seq) == r["stage_values"]
    assert min(seq).isoformat() == r["first_valid_utc"] and max(seq).isoformat() == r["last_valid_utc"]
    for h in (6, 12):
        for q in (16, 18):
            wr.writerow((b, t0.isoformat(), h, q, *window(seq, t0, h, 60, q), *window(obs, t0, h, 15, q)))
