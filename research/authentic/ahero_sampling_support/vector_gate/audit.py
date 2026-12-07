"""Exact roster and topology for three fixed Ahero/Ogira references."""
import csv
from collections import defaultdict
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
from sys import argv

points={"bridge_esIA":(34.920925,-.172314),
        "ogira_roster":(34.96,-.125),
        "ogira_minutes_hypothesis":(35+.061/60,-7.511/60)}
shift={"center":(0,0),"east":(.001,0),"west":(-.001,0),"north":(0,.001),"south":(0,-.001)}
csv_path,geo,out=map(Path,argv[1:4])

def ray(x,y,ring):
    hit=False
    for (x0,y0,*_),(x1,y1,*__) in zip(ring,ring[1:]+ring[:1]):
        cross=(x-x0)*(y1-y0)-(y-y0)*(x1-x0)
        if abs(cross)<1e-13 and min(x0,x1)<=x<=max(x0,x1) and min(y0,y1)<=y<=max(y0,y1):
            return None
        if (y0>y)!=(y1>y) and x<(x1-x0)*(y-y0)/(y1-y0)+x0:
            hit=not hit
    return hit

def contains(g,x,y):
    assert g["type"] in ("Polygon","MultiPolygon")
    polys=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
    for p in polys:
        test=[ray(x,y,r) for r in p]
        if test[0] and all(r is False for r in test[1:]): return True
    return False

with csv_path.open() as f:
    raw=list(csv.DictReader(f))
assert len(raw)==230028
rows={int(r["HYBAS_ID"]):r for r in raw}
assert len(rows)==len(raw)
def down(n):
    r=rows[n]
    return int(r["NEXT_DOWN"]) if int(r["ENDO"])!=2 else 0
reverse=defaultdict(list)
for n in rows:
    if (t:=down(n)):
        assert t in rows
        reverse[t].append(n)

def follow(start):
    seq=[]; seen=set(); n=start
    while n:
        assert n not in seen
        seq.append(n);seen.add(n);n=down(n)
    return seq

def upstream(n):
    seen={n}; stack=[n]
    while stack:
        u=stack.pop()
        for p in reverse[u]:
            assert p not in seen
            seen.add(p); stack.append(p)
    return seen
feat=json.loads(geo.read_text())["features"]
lookup={}
for key,(x,y) in points.items():
    for lbl,(dx,dy) in shift.items():
        ids=[int(f["properties"]["HYBAS_ID"]) for f in feat if contains(f["geometry"],x+dx,y+dy)]
        lookup[f"{key}:{lbl}"]={"longitude":x+dx,"latitude":y+dy,"ids":sorted(ids)}
root={k:lookup[k+":center"]["ids"][0] for k in points if len(lookup[k+":center"]["ids"])==1}
scope={}
all_required=set()
for n in sorted({i for d in lookup.values() for i in d["ids"]}):
    seq=follow(n); us=upstream(n); uarea=Decimal(rows[n]["UP_AREA"]); summed=sum(Decimal(rows[k]["SUB_AREA"]) for k in us)
    assert set(seq[1:]).isdisjoint(us)
    scope[n]=dict(
      downstream_chain=seq, stop_node=seq[-1], stop_reason="endorheic" if int(rows[seq[-1]]["ENDO"])==2 else "no_next",
      upstream_count=len(us),sum_km2=str(summed),published_up_area_km2=str(uarea),
      area_agrees=abs(summed-uarea)<=max(Decimal("1"),uarea*Decimal(".01")),
      provider_record={k:rows[n][k] for k in rows[n]},
      upstream_ids=sorted(us))
    all_required.update(seq,us)
compare={}
if "bridge_esIA" in root:
    b=root["bridge_esIA"]
    for k,n in root.items():
        if k=="bridge_esIA":continue
        compare[k]="same_polygon" if n==b else ("enters_bridge_polygon" if b in follow(n)[1:] else ("bridge_enters_ogira_polygon" if n in follow(b)[1:] else "different_upstream_branches" if follow(n)[-1]==follow(b)[-1] else "different_terminal_sinks"))
out.write_text(json.dumps(dict(points=lookup,center_ids=root,relationships=compare,polygons=scope,
       required_row_ids=sorted(all_required),layer_rows=len(rows),regional_candidates=len(feat)),indent=2,sort_keys=True)+"\n")
