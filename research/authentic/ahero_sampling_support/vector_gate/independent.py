"""Verify OGR+Python results by GEOS point tests and direct DBF graph closure."""
from decimal import Decimal
import json
from pathlib import Path
import re
import subprocess
from sys import argv

dbf,geo,res=map(Path,argv[1:])
want=json.loads(res.read_text())
layer="hybas_af_lev12_v1c"
for p in want["points"].values():
    sql=f"SELECT HYBAS_ID FROM {layer} WHERE ST_Contains(geometry, MakePoint({p['longitude']:.15f},{p['latitude']:.15f},4326))"
    run=subprocess.run(["ogrinfo","-dialect","SQLite","-sql",sql,str(geo)],check=True,capture_output=True,text=True)
    assert "ERROR" not in run.stderr
    ids=sorted(int(s) for s in re.findall(r"HYBAS_ID \(Integer(?:64)?\) = (\d+)",run.stdout))
    assert ids==p["ids"],(sql,ids,p)

raw=dbf.read_bytes()
count=int.from_bytes(raw[4:8],"little")
header=int.from_bytes(raw[8:10],"little")
stride=int.from_bytes(raw[10:12],"little")
assert count==want["layer_rows"]
fields={}; j=1
for i in range(32,header-1,32):
    d=raw[i:i+32]; width=d[16]; fields[d[:11].split(b"\x00")[0].decode()]=slice(j,j+width);j+=width
assert j==stride
records={}
for i in range(count):
    r=raw[header+i*stride:header+(i+1)*stride]
    assert r[0:1]==b" "
    nid,nxt,endo=[int(r[fields[k]]) for k in ("HYBAS_ID","NEXT_DOWN","ENDO")]
    records[nid]=(nxt if endo!=2 else 0,r[fields["SUB_AREA"]].strip().decode(),r[fields["UP_AREA"]].strip().decode())
assert len(records)==count
checks={}
for sid,expected in want["polygons"].items():
    n=int(sid); closure={n}; edges=[(k,d[0]) for k,d in records.items() if d[0]]
    passes=0
    while True:
        ext={k for k,d in edges if d in closure}
        if ext<=closure: break
        closure|=ext;passes+=1
    assert sorted(closure)==expected["upstream_ids"]
    assert sum(Decimal(records[k][1]) for k in closure)==Decimal(expected["sum_km2"])
    assert Decimal(records[n][2])==Decimal(expected["published_up_area_km2"])
    chain=expected["downstream_chain"]
    assert all(records[a][0]==b for a,b in zip(chain,chain[1:]))
    assert records[chain[-1]][0]==0
    checks[sid]={"reverse_expansion_rounds":passes,"downstream_nodes":len(chain)}
print(json.dumps(dict(verified_point_tests=len(want["points"]),direct_dbf_rows=count,graph_checks=checks),indent=2,sort_keys=True))
