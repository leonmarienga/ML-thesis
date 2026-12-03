"""Independent replay of expected membership and original clock fields if staged."""
import csv
from datetime import datetime, timedelta
from hashlib import sha256
from pathlib import Path
import re
import sys

def get(p):
    with Path(p).open() as f:return list(csv.DictReader(f,delimiter="\t"))
r=get("RESULTS.tsv")
expected=[
 ("",0),("",0),("late-vp",1),("late-vp",1),("late-vp",1),
 ("late-vp;late-state",1),("late-vp;late-state",1),("late-vp;late-state;late-fed",2),
 ("",0),("early-fed",1),("",0),("",0),("iowa-governor",1),
]
rows={x["id"]:x for x in get("VINTAGES.tsv")}
assert len(rows)==5 and len({x["vintage"] for x in rows.values()})==4
assert len({x["episode"] for x in rows.values()})==3
assert len(r)==len(expected)==13
assert tuple(x["test"] for x in r)==tuple(x["test"] for x in get("CUTOFFS.tsv"))
for x,(ids,n) in zip(r,expected):
    vals={}
    assert x["eligible_publications"]==ids
    for item in filter(None,ids.split(";")):
        z=rows[item]
        assert z["relation"]==">" and int(z["usd"])>0
        vals.setdefault(z["vintage"],set()).add(z["relation"]+z["usd"])
    assert all(len(s)==1 for s in vals.values()) and len(vals)==n
    recorded=dict(v.split(":") for v in x["eligible_vintages"].split(";") if v)
    assert recorded=={k:next(iter(v)) for k,v in vals.items()}
e={(x["record"],x["field"]):x["literal"] for x in get("CLOCK_EVIDENCE.tsv")}
diff=datetime.fromisoformat(e["late-vp","timestamp_body"])-datetime.fromisoformat(e["late-vp","json_ld_datePublished"])
assert diff==timedelta(hours=4,milliseconds=308)
print("13 cutoff cases; five publications represent four estimate vintages and three requests.")
print("Conflicting Vermont Public clocks differ by 4 hours and 0.308 seconds; earliest field withheld.")
if len(sys.argv)>1:
    p=Path(sys.argv[1])
    access={r["source"]:r for r in get("ACCESS.tsv")}
    for key in ("vp","ia"):
        raw=(p/key).read_bytes()
        assert str(len(raw))==access[key]["bytes"] and sha256(raw).hexdigest()==access[key]["body_sha256"]
    v=(p/"vp").read_text()
    a=(p/"ia").read_text()
    assert re.search(r'ArtP-datePublished.*?5:52 PM EDT.*?<meta content="2024-08-02T21:52:23\.308Z"',v,re.S)
    assert '"datePublished":"2024-08-02T17:52:23Z"' in v
    assert 'article:published_time" content="2024-08-02T21:52:23.308"' in v
    assert 'over $6 million in damage to public infrastructure' in v
    assert '<time datetime="2024-02-13T12:00:00Z" class="datetime">Tuesday, February 13, 2024' in a
    assert '"datePublished": "2024-02-13T06:00:00-0600"' in a
    assert '$8 million worth of damage that could be eligible' in a
    print("Both exact captured HTML responses and scoped native clock/amount fields checked.")
