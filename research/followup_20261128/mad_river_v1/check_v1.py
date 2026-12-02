"""Offline USGS metadata migration check. Reads no discharge observation dataset."""
from copy import deepcopy
from datetime import datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

V0_HASH = "f93cc3a62ab8e7867dd217231bbbef76c20feb0b3f0fd2397f78b391bd861a3d"
V1_HASH = "15d3994d54310e16388cf5ad2eb2358cce642e454ba2e88be3a5226bb7c8063b"
URL = "https://api.waterdata.usgs.gov/ogcapi/v1/collections/time-series-metadata/items?f=json&monitoring_location_id=USGS-04288000&parameter_code=00060&limit=12&skipGeometry=true"

def read(path, digest):
    raw = Path(path).read_bytes()
    assert sha256(raw).hexdigest() == digest
    return json.loads(raw)

def utc(s):
    if not isinstance(s,str) or not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d+)?(?:Z|\+00:00)",s):
        raise ValueError("Explicit UTC timestamp required")
    return datetime.fromisoformat(s.replace("Z","+00:00"))

def check(old,v):
    assert v["type"]=="FeatureCollection" and v["numberReturned"]==len(v["features"])==3
    assert [x["href"] for x in v["links"] if x["rel"]=="self"]==[URL]
    assert not any(x["rel"]=="next" for x in v["links"])
    before = next(x["series"] for x in old["rows"] if x["id"]=="time-series-metadata")
    after = [x["properties"] for x in v["features"]]
    assert all(x["id"]==x["properties"]["id"] for x in v["features"])
    prior = {x["feature_id"]:x for x in before}
    fresh = {x["id"]:x for x in after}
    assert len(prior)==len(fresh)==3 and prior.keys()==fresh.keys()
    peer = ("monitoring_location_id","parameter_code","statistic_id","unit_of_measure","primary",
            "computation_identifier","computation_period_identifier")
    for key, a in prior.items():
        b=fresh[key]
        assert all(a[k]==b[k] for k in peer)
        assert ("begin_utc" not in b and "end_utc" not in b
                and utc(a["begin_utc"])==utc(b["begin"])<=utc(b["end"]))
    q=[x for x in after if x["statistic_id"]=="00011"]
    assert len(q)==1
    b=q[0]
    assert tuple(b[k] for k in peer)==("USGS-04288000","00060","00011","ft^3/s","Primary","Instantaneous","Points")
    assert utc(b["begin"])<=utc("2024-07-09T12:00:00Z")<utc("2024-07-12T12:00:00Z")<=utc(b["end"])
    return {"time_series_id":b["id"],"begin":b["begin"],"end":b["end"],
            "end_change_hours":(utc(b["end"])-utc(prior[b["id"]]["end_utc"]))/timedelta(hours=1),
            "feature_ids_matched":len(fresh),"timestamp_fields":["begin","end"],"utc_required":True}

if __name__=="__main__":
    old=read(sys.argv[1],V0_HASH)
    v=read(Path(__file__).with_name("usgs-v1-series.json"),V1_HASH)
    result=check(old,v)
    assert result["end_change_hours"]==24
    for mutation in ("naive","legacy_only","incomplete","wrong_unit","duplicate","pagination"):
        w=deepcopy(v)
        p=next(x["properties"] for x in w["features"] if x["properties"]["statistic_id"]=="00011")
        if mutation=="naive": p["begin"]=p["begin"][:-6]
        if mutation=="legacy_only": p["begin_utc"]=p.pop("begin")
        if mutation=="incomplete": p["end"]="2024-07-12T11:59:59Z"
        if mutation=="wrong_unit": p["unit_of_measure"]="m^3/s"
        if mutation=="duplicate": w["features"][0]=deepcopy(w["features"][2])
        if mutation=="pagination": w["links"].append({"rel":"next","href":URL})
        try:
            check(old,w)
        except (ValueError,KeyError,AssertionError):
            continue
        raise AssertionError("Mutation accepted: "+mutation)
    result["rejected_mutations"]=6
    print(json.dumps(result,indent=2))
