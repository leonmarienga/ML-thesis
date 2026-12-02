"""Reconcile names, dimensions, dates and rounding, without a forecast score."""
from decimal import Decimal as D
from hashlib import sha256
import json
from pathlib import Path

root=Path(__file__).parent
def load(name,d):
    raw=(root/name).read_bytes()
    assert sha256(raw).hexdigest()==d
    return raw
p=json.loads(load("mad-river-2024-peaks.json","cf3835340073622318290b261af2cf707b34098b6500d17c81ccd4df6b27e604"))
load("nws-table2.png","12e1d3f7725520b0a83ac7c6ff47a4fbe1252215474dc75864ca9c77a0ca356d")
assert p["numberReturned"]==len(p["features"])==2
assert not any(x["rel"]=="next" for x in p["links"])
rows={x["properties"]["parameter_code"]:x["properties"] for x in p["features"]}
assert set(rows)=={"00060","00065"}
q,h=(rows[k] for k in ("00060","00065"))
assert all(r["monitoring_location_id"]=="USGS-04288000" and r["water_year"]==2024
           and r["time"]=="2024-07-11" and r["qualifier"] is None and r["peak_since"] is None
           for r in (q,h))
assert q["time_series_id"]=="76085dbfa0fe4c49b6255c45b5b42b4a"
assert q["time_series_id"]!=h["time_series_id"]
assert q["unit_of_measure"]=="ft^3/s" and h["unit_of_measure"]=="ft"
assert h["time_of_day"]==q["time_of_day"]=="06:15:00+00:00"
# Visual transcription of NWS Table 2, row headed “Mad R. at Moretown”.
nws_crest=D("13.5")
assert D(h["value"]).quantize(D("0.1"))==nws_crest
assert "403" in (root/"events-status.txt").read_text()
print(json.dumps(dict(stn_catalog_http=403,peak_records=2,site=q["monitoring_location_id"],
                      water_year=q["water_year"],date=q["time"],native_time_literal=q["time_of_day"],
                      stage_ft=h["value"],discharge_cfs=q["value"],
                      nws_table2_display_ft=str(nws_crest),same_after_rounding=True,
                      independent_observations_claimed=False),indent=2))
