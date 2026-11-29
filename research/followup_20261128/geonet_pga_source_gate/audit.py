"""Audit two retrospective GeoNet discovery fixtures; not a model evaluation."""
import csv
import hashlib
import json
import math
import sys
from datetime import datetime
from pathlib import Path

root = Path(sys.argv[1])
episodes = ("2016p858000", "2020p666015")
hashes = {}
def read(name):
    data = (root / name).read_bytes()
    hashes[name] = hashlib.sha256(data).hexdigest()
    return data

manifest = list(csv.DictReader(read("usgs_manifest.csv").decode().splitlines()))
results, sites, instruments = [], [], []
for code in episodes:
    strong = json.loads(read(f"{code}.json"))
    catalog = json.loads(read(f"{code}.event"))
    assert strong["type"] == catalog["type"] == "FeatureCollection"
    [event] = catalog["features"]
    m = strong["metadata"]
    origin = datetime.fromisoformat(event["properties"]["time"].replace("Z", "+00:00"))
    assert m["event_id"] == event["properties"]["publicID"] == code
    assert m.get("version")
    same_time = []
    for row in manifest:
        t = datetime.fromisoformat(row["origin_utc"])
        if abs((t - origin).total_seconds()) <= 120:
            same_time.append(row["event_id"])
    props = [feature["properties"] for feature in strong["features"]]
    station = {(p["network"], p["station"]) for p in props}
    instrument = {(p["network"], p["station"], p["location"]) for p in props}
    assert len(instrument) == len(props) == len({f["id"] for f in strong["features"]})
    assert all(f["geometry"]["type"] == "Point" for f in strong["features"])
    available = [p["pga_h"] for p in props if "pga_h" in p]
    assert all(math.isfinite(v) and v > 0 for v in available)
    sites.append(station)
    instruments.append(instrument)
    results.append({
        "event_id": code,
        "catalog_origin_utc": event["properties"]["time"],
        "processed_version_id": m["version"],
        "feature_rows": len(props),
        "positive_horizontal_pga_rows": len(available),
        "horizontal_pga_missing_stations": [p["station"] for p in props if "pga_h" not in p],
        "pga_max_percent_g": max(available),
        "pga_max_g": max(available) / 100,
        "site_or_rupture_columns_in_payload": sorted({k for p in props for k in p} & {"vs30", "vs30_mps", "rjb", "rjb_km", "rrup", "rrup_km"}),
        "prior_usgs_manifest_origins_within_two_minutes": same_time,
    })
print(json.dumps({
    "scope": "retrospective discovery only; no transfer or decision-time validation",
    "source_sha256": hashes,
    "prior_manifest_events": len(manifest),
    "events": results,
    "shared_network_stations": len(set.intersection(*sites)),
    "shared_network_station_locations": len(set.intersection(*instruments)),
}, indent=2, sort_keys=True))
