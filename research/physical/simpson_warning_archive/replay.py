import datetime as dt
import hashlib as h
import json,re
from pathlib import Path
import zipfile

archive=Path("FRWOUN_20230331.zip")
assert h.sha256(archive.read_bytes()).hexdigest()=="f28ac9020cd70cf442a30bdfc9c6dbb96435c435e8071ab4cca702bcf9d16b68"
rows=[]
with zipfile.ZipFile(archive) as f:
 for n in sorted(f.namelist()):
    assert re.fullmatch(r"FRWOUN_20230331\d{4}\.txt",n)
    raw=f.read(n); s=raw.decode("ascii")
    header=re.search(r"^WOUS44 KOUN 31(\d{4})$",s,re.M)[1]
    zone,expire=re.search(r"^(OKZ\d{3})-31(\d{4})-$",s,re.M).groups()
    local=re.search(r"^(\d{3,4}) (AM|PM) CDT Fri Mar 31 2023$",s,re.M)
    body=dt.datetime.strptime(f"{int(local[1][:-2])}:{local[1][-2:]} {local[2]}","%I:%M %p")+dt.timedelta(hours=5)
    body=body.strftime("%H%M")
    assert body==n[-8:-4]
    msg=re.search(r"has (issued|continued) a\s*Fire Warning",s,re.I)[1].lower()
    polygon=[int(a) for a in re.search(r"LAT\.\.\.LON\s*((?:\d{4}\s+)+)",s)[1].split()]
    rows.append(dict(sha256=h.sha256(raw).hexdigest(),filename=n,body=body,header=header,zone=zone,
                     code_expires=expire,action=msg,points=list(zip(polygon[::2],polygon[1::2]))))
assert len(rows)==4
initial,last=[r for r in rows if r["zone"]=="OKZ019"]
assert (initial["action"],last["action"])==("issued","continued")
def minutes(hhmm):return int(hhmm[:2])*60+int(hhmm[2:])
def twice_area(pts):
 return abs(sum(a*d-b*c for (a,b),(c,d) in zip(pts,pts[1:]+pts[:1])))
cutoffs=['1910','1911','1912','1913','2037','2038']
result=dict(rows=rows,body_header_delta_min=[minutes(r['header'])-minutes(r['body']) for r in rows],
    test_cutoffs=cutoffs, body_versions=[sum(r['body']<=c for r in (initial,last)) for c in cutoffs],
    both_markers_versions=[sum(max(r['body'],r['header'])<=c for r in (initial,last)) for c in cutoffs],
    authenticated_receipt_versions=[0]*len(cutoffs),
    old_and_new_shoelace_twice_area_grid_units=[twice_area(r['points']) for r in (initial,last)],
    shared_vertices=len(set(initial['points'])&set(last['points'])))
print(json.dumps(result,indent=2,sort_keys=True))
