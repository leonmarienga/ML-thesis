"""Reconcile sources without promoting a qualified reading or rewriting stage archives."""
from datetime import datetime, timezone
from decimal import Decimal as D
import csv
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import urlsplit,parse_qs
import sys

root=Path(sys.argv[1])
stage=Path(sys.argv[2])
doc=json.loads(Path("PEAK.json").read_bytes())
url=urlsplit(Path("PEAK.url").read_text().strip())
assert (url.scheme,url.netloc,url.path)==("https","api.waterdata.usgs.gov","/ogcapi/v1/collections/peaks/items")
assert parse_qs(url.query)==dict(monitoring_location_id=["USGS-12200500"],water_year=["2022"],limit=["25"],f=["json"])
assert re.findall(rb"(?m)^HTTP/[^ ]+ (\d{3})\b",Path("PEAK.headers").read_bytes())[-1]==b"200"
assert re.findall(rb"(?m)^HTTP/[^ ]+ (\d{3})\b",Path("DATE_QUERY.headers").read_bytes())[-1]==b"400"
assert json.loads(Path("DATE_QUERY.json").read_bytes())["code"]=="InvalidQuery"
assert doc["numberReturned"]==len(doc["features"])==2 and not any(x["rel"]=="next" for x in doc["links"])
p={x["properties"]["parameter_code"]:x["properties"] for x in doc["features"]}
assert set(p)=={"00060","00065"}
for r in p.values():
    assert r["monitoring_location_id"]=="USGS-12200500" and r["water_year"]==2022 and r["time"]=="2021-11-16"
assert p["00065"]["unit_of_measure"]=="ft" and p["00060"]["unit_of_measure"]=="ft^3/s"
assert p["00065"]["qualifier"]==["EQUIP"] and set(p["00060"]["qualifier"])=={"EQUIP","REGULATED"}
assert p["00065"]["time_of_day"]==p["00060"]["time_of_day"]
t=p["00065"]["time"]+"T"+p["00065"]["time_of_day"]
scope=json.loads(stage.read_bytes())
assert any(r["utc"]==t and r["qualifier"]==["EQUIP"] for r in scope["excluded_records"])
capture=root/"stage-06.json"
idx=json.loads((root/"status.json").read_bytes())
assert hashlib.sha256(capture.read_bytes()).hexdigest()==idx["partitions"][5]["sha256"]
matches=[x["properties"] for x in json.loads(capture.read_bytes())["features"] if x["properties"]["time"]==t]
assert len(matches)==1 and matches[0]["value"]==p["00065"]["value"] and matches[0]["qualifier"]==["EQUIP"]
assert matches[0]["parameter_code"]=="00065" and matches[0]["monitoring_location_id"]=="USGS-12200500"
memo={r["quantity"]:r["value"] for r in csv.DictReader(Path("MEMO_VALUES.tsv").open(),delimiter="\t")}
cres=D(p["00065"]["value"])
over=D(memo["usgs_peak_surface_elevation"])
shift=D(memo["station_datum_offset"])
assert cres+shift==over and D(memo["usgs_peak_discharge"])==D(p["00060"]["value"])
assert datetime.fromisoformat(memo["usgs_peak_clock"]).astimezone(timezone.utc).isoformat()==t
detail={
    "official_api_dates_requested":"water year 2022 only",
    "same_qualified_continuous_row_utc":t,
    "api_annual_stage_ft_local":str(cres),
    "stage_qualifier":p["00065"]["qualifier"],
    "api_annual_flow_cfs":p["00060"]["value"],
    "flow_qualifiers":p["00060"]["qualifier"],
    "datum_offset_ft":str(shift),
    "converted_peak_surface_elevation_ft_navd88":str(over),
    "hwm_difference_ft_navd88":{k:str(D(memo[k])-over) for k in ("nearby_debris_mark","nearby_wash_mark","downstream_stake")},
    "noaa_provisional_crest_ft_local":memo["noaa_listed_provisional_crest"],
    "noaa_minus_qualified_usgs_stage_ft":str(D(memo["noaa_listed_provisional_crest"])-cres),
    "unchanged_admitted_native_sample_maximum_ft":scope["index_native"]["peak_ft"],
    "qualified_peak_admitted_to_clean_continuous_series":False,
    "original_warning_recipient_time_established":False,
    "clock_reconstruction_attempted":False
}
print(json.dumps(detail,sort_keys=True,indent=2))
