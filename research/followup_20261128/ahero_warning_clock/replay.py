"""Verify issue clocks and declared warning geometry; not effect or receipt."""
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree
from hashlib import sha256
import csv, json, re, sys

p=Path(__file__).resolve().parent
cap="{urn:oasis:names:tc:emergency:cap:1.2}"
digest=dict(reversed(x.split()) for x in (p/"CAPTURE_SHA256.txt").read_text().splitlines())

def read(name):
    b=(Path(sys.argv[1])/name).read_bytes()
    if sha256(b).hexdigest()!=digest[name]: raise ValueError(f"changed bytes: {name}")
    return b

def utc(value):
    d=datetime.fromisoformat(value)
    if d.utcoffset() is None: raise ValueError("timezone required")
    return d.astimezone(timezone.utc)

def inside(pt,ring):
    x,y=pt
    n=0
    for (a,b),(c,d) in zip(ring,ring[1:]):
        # Boundary is never inferred as interior.
        if (min(a,c)<=x<=max(a,c) and min(b,d)<=y<=max(b,d)
            and (c-a)*(y-b)==(x-a)*(d-b)):
            return "boundary"
        if (b>y)!=(d>y) and x < a+(c-a)*(y-b)/(d-b):
            n+=1
    return "inside" if n%2 else "outside"

def rings(cap_root):
    r=[]
    for i in cap_root.findall(f"{cap}info"):
        assert len(i.findall(f".//{cap}circle"))==0
        for poly in i.findall(f".//{cap}polygon"):
            one=[tuple(reversed(tuple(map(float,pt.split(","))))) for pt in poly.text.split()]
            assert len(one)>=4 and one[0]==one[-1]
            assert all(-180<=x<=180 and -90<=y<=90 for x,y in one)
            r.append(one)
    return r

def main():
    geometry=rings(ElementTree.fromstring(read("cap.xml")))
    a=ElementTree.fromstring(read("cap.xml"))
    assert a.findtext(cap+"status")=="Actual" and a.findtext(cap+"scope")=="Public"
    assert a.findtext(cap+"msgType")=="Alert" and len(a.findall(cap+"info"))==1
    info=a.find(cap+"info")
    assert info.findtext(cap+"event")=="Heavy rainfall"
    issue=utc(a.findtext(cap+"sent"))
    effective,onset,expires=[utc(info.findtext(cap+k)) for k in ("effective","onset","expires")]
    assert issue==effective<onset<expires
    map_str=re.search(r"const geojson = (\{.*?\});",read("cap.html").decode())[1]
    g=json.loads(map_str)
    f=g["features"]
    assert len(f)==1 and f[0]["geometry"]["type"]=="MultiPolygon"
    view=f[0]["geometry"]["coordinates"]
    assert all(len(x)==1 for x in view)
    raw_rings=[[list(pt) for pt in r] for r in geometry]
    # CAP order and polygon order need not agree; every ring must match exactly as issued.
    normalize=lambda r:sorted(json.dumps(x,separators=(",",":")) for x in r)
    assert normalize([list(reversed(r)) for r in raw_rings])==normalize([x[0] for x in view])
    points={}
    for row in csv.DictReader((p/"SITES.tsv").open(),delimiter="\t"):
        loc=float(row["lon"]),float(row["lat"])
        points[row["id"]]=[inside(loc,r) for r in geometry]
    publication=utc(re.search(r'property="article:published_time" content="([^"]+)"',read("kbc.html").decode())[1])
    assert onset<publication<expires
    sec=lambda d:int(d.total_seconds())
    print(json.dumps(dict(identifier=a.findtext(cap+"identifier"),sent=issue.isoformat(),effective=effective.isoformat(),
        onset=onset.isoformat(),expires=expires.isoformat(),kbc_article_publication_field=publication.isoformat(),
        issue_to_article_seconds=sec(publication-issue),article_to_expiry_seconds=sec(expires-publication),
        membership_by_ring=points,cap_to_display_ring_match_after_reversal=True,polygon_vertex_counts=list(map(len,geometry)),
        no_proven_receipt_or_local_forecast=True),sort_keys=True,indent=2))

if __name__=="__main__":
    main()
