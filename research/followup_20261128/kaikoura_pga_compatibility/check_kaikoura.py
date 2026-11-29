"""Discovery fixture: compare two archived summaries, not waveform reprocessing."""
import csv
import hashlib
import io
import json
import math
import statistics
import sys
import zipfile
from pathlib import Path

archive, api_path = map(Path, sys.argv[1:])
pins = [
    "121f2965b60eb4504a223522e97bb22a654bed1f7372dcdc02a599eb6eeae589",
    "122b25cce0781a5d9caed652c44a5c244baed4f96bd79c65fe8c65fc4394de35",
]
for path, pin in zip((archive, api_path), pins):
    if hashlib.sha256(path.read_bytes()).hexdigest() != pin:
        raise ValueError(f"Source revision mismatch: {path}")
event = "2016p858000"
origin = "2016-11-13T11:02:56.346Z"
def product(suffix):
    with zipfile.ZipFile(archive) as z:
        with z.open("NZdatabase_flatfile_PSA_5pc_" + suffix + ".csv") as f:
            rows = [r for r in csv.DictReader(io.TextIOWrapper(f)) if r["CuspID"] == event]
    assert all(r["Origin_time"] == origin for r in rows)
    keyed = {r["Record"]: r for r in rows}
    assert len(keyed) == len(rows)
    return keyed

gm = product("GeoMean")
lhc = product("LargerHorizontalComponent")
assert gm.keys() == lhc.keys()
api = json.loads(api_path.read_bytes())
assert api["metadata"]["event_id"] == event
stations = {(f["properties"]["network"], f["properties"]["station"], f["properties"]["location"]): f
            for f in api["features"]}
assert len(stations) == len(api["features"])
paired, coordinate_rejects = [], []
for key, row in gm.items():
    date, clock, station, location = key.split("_")
    assert station == row["SiteCode"]
    alt = lhc[key]
    assert alt["SiteCode"] == station
    record = stations.get(("NZ", station, location))
    if record is None:
        continue
    lon, lat = record["geometry"]["coordinates"]
    if abs(lon - float(row["StationLon"])) >= 0.001 or abs(lat - float(row["StationLat"])) >= 0.001:
        coordinate_rejects.append(key)
        continue
    values = (record["properties"]["pga_h"] / 100, float(row["PGA_Geomean"]), float(alt["PGA_LHC"]))
    assert all(math.isfinite(v) and v > 0 for v in values)
    assert values[2] >= values[1]
    paired.append((key, *values))
def deviation(component):
    errors = [abs(r[1] / r[component] - 1) for r in paired]
    return dict(within_1_percent=sum(e <= .01 for e in errors),
                within_5_percent=sum(e <= .05 for e in errors),
                median_absolute_relative_disagreement_percent=round(100*statistics.median(errors), 6))
def eligible(row):
    return float(row["Vs30"]) > 0 and all(float(row[x]) >= 0 for x in ["Rjb_km","Rrup_km"])
print(json.dumps(dict(event_id=event, origin_utc=origin, source_sha256=pins,
    old_component_pairs=len(gm), api_station_locations=len(stations),
    matched_station_locations=len(paired), coordinate_rejects=coordinate_rejects, flatfile_with_site_and_path=sum(map(eligible, gm.values())),
    api_vs_legacy_geomean=deviation(2), api_vs_legacy_larger=deviation(3),
    legacy_trigger_flags={v:sum(r["S_Trigger_Flag"]==v for r in gm.values()) for v in sorted({r["S_Trigger_Flag"] for r in gm.values()})},
    scope="single examined event; summary comparison, not transfer or exact waveform identity"),indent=2))
