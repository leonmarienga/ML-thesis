"""Join exact HydroBASINS IDs to the independent ancillary pour-point layer."""
from collections import Counter
from math import asin,cos,radians,sin,sqrt
import json
from pathlib import Path
from sys import argv
polygon,pour=map(Path,argv[1:])
r=json.loads(polygon.read_text())
features=json.loads(pour.read_text())["features"]
common={int(v) for v in r["center_ids"].values()}
assert len(common)==1
sid=next(iter(common))
n=r["polygons"][str(sid)]["downstream_chain"][1]
assert Counter(int(f["properties"]["HYBAS_ID"]) for f in features)=={sid:1,n:1}
pair={int(f["properties"]["HYBAS_ID"]):f["geometry"]["coordinates"] for f in features}
assert all(f["geometry"]["type"]=="Point" for f in features)
def km(a,b):
    x,y,u,v=map(radians,[*a,*b])
    return 6371.0088*2*asin(sqrt(sin((v-y)/2)**2+cos(y)*cos(v)*sin((u-x)/2)**2))
c={p:v for p,v in r["points"].items() if p.endswith(":center")}
print(json.dumps(dict(joined_polygon=sid,next_down=n,points_lon_lat=pair,
  distances_to_common_pour_km={p:round(km((v["longitude"],v["latitude"]),pair[sid]),6) for p,v in c.items()},
  distance_to_next_pour_km=round(km(pair[sid],pair[n]),6)),indent=2,sort_keys=True))
