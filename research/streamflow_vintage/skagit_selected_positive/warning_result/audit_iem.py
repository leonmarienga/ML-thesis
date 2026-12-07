"""Offline, fail-closed warning-only ledger from the preserved response bodies."""
import csv
from datetime import datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import parse_qs, urlsplit
from zipfile import ZipFile
import sys

root = Path(sys.argv[1])
rows = json.loads((root / "INDEX.json").read_text())
plan = list(csv.DictReader(open("REQUEST_PLAN.tsv",encoding="ascii"),delimiter="\t"))
parents = {f"{r['entity'][:6]}_{datetime.fromisoformat(r['start_utc']):%Y%m%d%H}_{datetime.fromisoformat(r['end_utc']):%Y%m%d%H}"
           for r in plan if r["archive"]=="IEM"}
actual = {r["partition"]:r for r in rows}
assert len(actual)==len(rows) and {k for k,r in actual.items() if r["parent"] is None}==parents
def hours(lo,hi):
    return int((hi-lo).total_seconds()/3600)
covered = 0
entry_ids=set()
candidates={}
keys=set()
expected_hour_keys=set()
trailing=0
uncovered=[]
for part,r in actual.items():
    pil,start,end=part.split("_")
    lo,hi=[datetime.strptime(x,"%Y%m%d%H") for x in (start,end)]
    owner=r["parent"]
    if owner:
        assert owner in parents and actual[owner]["status"]=="capped" and hours(lo,hi)==12
        oldpil,oldstart,oldend=owner.split("_")
        assert pil==oldpil and ((start==oldstart and hi.hour==12 and lo.date()==hi.date()) or
                              (end==oldend and lo.hour==12 and hi-lo==timedelta(hours=12)))
    if r["status"]=="capped" and not owner:
        assert sum(x["parent"]==part for x in rows)==2
    base=root/part
    assert base.with_suffix(".url").read_text().strip()==r["url"]
    url=urlsplit(r["url"])
    assert (url.scheme,url.netloc,url.path)==("https","mesonet.agron.iastate.edu","/cgi-bin/afos/retrieve.py")
    args={key:[value] for key,value in dict(pil=pil,center="KSEW",sdate=lo.strftime("%Y-%m-%dT%H:%MZ"),
                                          edate=hi.strftime("%Y-%m-%dT%H:%MZ"),fmt="zip",limit="100").items()}
    assert parse_qs(url.query)==args
    for key in ("body","headers"):
        p=base.with_suffix("."+key)
        assert (sha256(p.read_bytes()).hexdigest() if p.exists() else None)==r[key+"_sha256"]
    if r["status"]=="invalid" or r["status"]=="capped" and owner:
        uncovered.append(part)
        continue
    header=base.with_suffix(".headers").read_bytes()
    assert re.findall(rb"(?m)^HTTP/[^ ]+ (\d{3})\b",header)[-1]==b"200"
    with ZipFile(base.with_suffix(".body")) as z:
        assert z.testzip() is None and len(z.infolist()) == r["members"]
        if r["status"]=="capped":
            assert r["members"]>=100
            continue
        assert r["status"]=="ok" and r["members"]<100
        for i in range(hours(lo,hi)):
            hour=(pil,lo+timedelta(hours=i))
            assert hour not in expected_hour_keys
            expected_hour_keys.add(hour)
        covered+=hours(lo,hi)
        for m in z.infolist():
            match=re.fullmatch(pil+r"_(\d{12})\.txt",m.filename)
            assert match
            clock=datetime.strptime(match[1],"%Y%m%d%H%M")
            assert lo<=clock<=hi
            if clock==hi:
                trailing+=1
                continue
            b=z.read(m)
            ident=m.filename+":"+sha256(b).hexdigest()
            entry_ids.add(ident)
            sections=b.split(b"$$")
            for idx,block in enumerate(sections):
                h=re.findall(rb"(?m)^/MVEW1\.[^\r\n]+",block)
                if not h:
                    continue
                p=re.findall(rb"(?m)^/O\.([A-Z]{3})\.KSEW\.FL\.([A-Z])\.(\d{4})\.[^\r\n]+",block)
                hlines=re.findall(rb"(?m)^/[A-Z0-9]{5}\.[0-9NU]\.[^\r\n]+",block)
                hdr_ok=re.search(rb"(?m)^WGUS\d{2} KSEW "+clock.strftime("%d%H%M").encode()+rb"(?:\s|$)",b) is not None
                h_txt=[x.decode("ascii") for x in h]
                p_txt=[[field.decode() for field in x] for x in p]
                year_set={1900+int(x) if int(x)>69 else 2000+int(x)
                          for item in h_txt for x in re.findall(r"\.(\d\d)\d{4}T\d{4}Z(?=\.)",item)
                          if x!="00"}
                key=None
                if len(h)==len(hlines)==len(p)==1 and hdr_ok and year_set=={2021} and p_txt[0][1] in ("W","Y"):
                    key="-".join(["2021","KSEW","FL",*p_txt[0][1:]])
                    keys.add(key)
                detail=dict(source_id=ident,archive_utc=clock.isoformat()+"Z",segment=idx,
                            header_agrees=hdr_ok,p=p_txt,h=h_txt,other_h_count=len(hlines)-len(h),event_key=key)
                ck=(ident,idx)
                assert ck not in candidates or candidates[ck]==detail
                candidates[ck]=detail
out=dict(planned_product_hours=480,captured_product_hours=covered,uncovered=sorted(uncovered),
         distinct_office_member_ids=len(entry_ids),trailing_boundary_exclusions=trailing,
         candidates=[candidates[k] for k in sorted(candidates)],dated_event_keys=sorted(keys),
         stage_read=False,public_receipt_established=False)
print(json.dumps(out,indent=2,sort_keys=True))
