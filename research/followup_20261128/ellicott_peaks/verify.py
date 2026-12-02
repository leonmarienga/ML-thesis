import csv
import hashlib
import json
from decimal import Decimal as D
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

root = Path(__file__).resolve().parent
rows = list(csv.DictReader((root/"TABLE2_2018.csv").open()))
assert [(r["station_id"],r["reach"],r["area_mi2"],r["peak_cfs"],r["method"]) for r in rows] == [
    ("01589017","Hudson Branch","1.26","3000","culvert-plus-overflow"),
    ("01589019","Tiber Branch","0.53","2700","slope-area"),
    ("01589021","New Cut Branch","1.53","6160","slope-area")]
digests = {name: h for h,name in (s.split() for s in (root/"SOURCE_SHA256.txt").read_text().splitlines())}
assert set(digests)=={r["station_id"]+".json" for r in rows}
for r in rows:
    sid = r["station_id"]
    name = sid+".json"
    raw = (root/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digests[name]
    obj = json.loads(raw)
    assert (obj["type"],obj["features"],obj["numberReturned"])==("FeatureCollection",[],0)
    link, = [x["href"] for x in obj["links"] if x["rel"]=="self"]
    assert urlsplit(link).path=="/ogcapi/v1/collections/peaks/items"
    assert parse_qs(urlsplit(link).query)=={"f":["json"],"monitoring_location_id":["USGS-"+sid],
        "water_year":["2018"],"limit":["10"],"skipGeometry":["true"]}
    print(sid, "OGC rows=0; Table 2 peak/area =", format(D(r["peak_cfs"])/D(r["area_mi2"]), ".1f"), "cfs/mi2")
