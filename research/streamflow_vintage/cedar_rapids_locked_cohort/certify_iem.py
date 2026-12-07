"""Read saved IEM responses only; reconcile exact query coverage and CIDI4 records."""
from collections import Counter
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import csv
import json
import re
import sys

PIL = {"FLWDVN", "FLSDVN"}
ONE_HOUR = timedelta(hours=1)
OK = {"zip_response", "capped"}
WMO = re.compile(rb"(?m)^WGUS\d\d KDVN ([0-9]{6})(?:\s|$)")
P = re.compile(rb"^/O\.([A-Z]{3})\.KDVN\.FL\.([AWY])\.(\d{4})\.([0-9]{6}T[0-9]{4}Z)\.([0-9]{6}T[0-9]{4}Z)/$")
H = re.compile(rb"^/([A-Z0-9]{5})\.[^\r\n]+/")


def digest(data):
    return sha256(data).hexdigest()


def utc(value):
    return datetime.strptime(value, "%Y%m%d%H").replace(tzinfo=timezone.utc)


def hours(pil, a, b):
    assert a < b
    return {(pil,a + i*ONE_HOUR) for i in range((b-a)//ONE_HOUR)}


def classify(body, pil, when):
    body = body.replace(b"\r\r\n", b"\n").replace(b"\r\n",b"\n")
    wmo = WMO.search(body)
    header_ok = bool(wmo and wmo[1] == when.strftime("%d%H%M").encode()
                     and pil.encode() in body.splitlines())
    segments = []
    for segment in body.split(b"$$"):
        lines = [s.strip() for s in segment.splitlines()]
        all_h = [(i,H.match(x)) for i,x in enumerate(lines) if H.match(x)]
        selected = [(i,m) for i,m in all_h if m[1]==b"CIDI4"]
        for i,m in selected:
            previous = P.match(lines[i-1]) if i else None
            hvtec = lines[i].decode("ascii",errors="replace")
            codes=[x for x in lines if re.match(rb"^/[A-Z]\.[A-Z]{3}\.", x)]
            # Adjacent exact P/H pair only; exclude multi-gauge/multi-P
            # segments from point estimates rather than infer their binding.
            admitted = bool(previous and len(codes)==len(all_h)==1 and header_ok)
            segments.append({"hvtec":hvtec,"admitted":admitted,
                "pvtec": [x.decode("ascii") for x in previous.groups()] if previous else None})
    return {"wmo_and_pil_checked":header_ok,"authored_archive_utc":when.isoformat(),"segments":segments}


def output_zip(path, data):
    with ZipFile(path,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
        for (member,sha),blob in sorted(data.items()):
            name = member.removesuffix(".txt")+"_"+sha+".txt"
            i=ZipInfo(name,(2026,12,7,0,0,0))
            i.create_system=3
            i.external_attr=0o100644<<16
            z.writestr(i,blob,compress_type=ZIP_DEFLATED,compresslevel=9)


def certify(directory, roster, state, out):
    with roster.open() as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    scheduled=set()
    for r in rows:
        if r["archive"]=="IEM":
            k, office = r["entity"].split("/")
            assert k in PIL and office == "KDVN"
            scheduled |= hours(k,datetime.fromisoformat(r["start_utc"]),datetime.fromisoformat(r["end_utc"]))
    assert len(scheduled)==4512
    covered, catalog, selected = set(), set(), {}
    classifications={}
    partition_ids=[]
    evidence=[]
    states=[]
    for row in map(json.loads,state.read_text().splitlines()):
        k,x,y = row["partition"].split("_")
        a,b=utc(x),utc(y)
        requested=hours(k,a,b)
        assert k in PIL and requested <= scheduled
        partition_ids.append(row["partition"])
        status=row["state"]
        states.append(status)
        if status not in OK:
            continue
        name=directory/row["partition"]
        raw=name.with_suffix(".body").read_bytes()
        headers=name.with_suffix(".headers").read_bytes()
        url=name.with_suffix(".url").read_text().strip()
        q=urlsplit(url)
        assert (q.scheme,q.netloc,q.path)==("https","mesonet.agron.iastate.edu","/cgi-bin/afos/retrieve.py")
        assert {key:v for key,v in parse_qs(q.query).items()} == {
            "pil":[k],"center":["KDVN"],"fmt":["zip"],"limit":["100"],
            "sdate":[a.strftime("%Y-%m-%dT%H:%MZ")],"edate":[b.strftime("%Y-%m-%dT%H:%MZ")]}
        assert digest(raw)==row["sha256"]
        assert re.search(rb"(?m)^HTTP/(1\.1|2) 200\b",headers)
        with ZipFile(BytesIO(raw)) as z:
            infos=z.infolist()
            assert len(infos)==row["members"] and z.testzip() is None
            facts={"url":url,"partition":row["partition"],"body_sha256":digest(raw),
                   "headers_sha256":digest(headers),"members":len(infos),"state":status}
            evidence.append(facts)
            if status=="capped":
                assert len(infos)>=100
                continue
            assert len(infos)<100 and not requested & covered
            covered |= requested
            trailing = 0
            hits = []
            for info in infos:
                m=re.fullmatch(r"(FL[WS]DVN)_(\d{12})\.txt",info.filename)
                assert m and m[1]==k
                when=datetime.strptime(m[2],"%Y%m%d%H%M").replace(tzinfo=timezone.utc)
                assert a <= when <= b
                if when==b:
                    trailing+=1
                    continue
                body=z.read(info)
                key=(info.filename,digest(body))
                catalog.add(key)
                assert WMO.search(body), ("office_header_invalid",info.filename)
                if not re.search(rb"(?m)^/CIDI4\.",body):
                    continue
                hits.append(":".join(key))
                selected[key]=body
                classifications[":".join(key)]=classify(body,k,when)
            assert trailing==row["boundary_duplicates"]
            assert sorted(hits)==sorted(row["matching_member_keys"])
    assert len(partition_ids)==len(set(partition_ids))
    admitted = sorted({(2000+int(part["pvtec"][3][:2]), "KDVN", "FL", part["pvtec"][1],part["pvtec"][2])
                for match in classifications.values() for part in match["segments"]
                if part["admitted"] and part["pvtec"][3]!="000000T0000Z"})
    unresolved_event_year = sum(part["admitted"] and part["pvtec"][3]=="000000T0000Z"
                for match in classifications.values() for part in match["segments"])
    output_zip(out,selected)
    return {
        "planned_hours":len(scheduled),"covered_hours":len(covered),
        "uncovered_hours":len(scheduled-covered),"statuses":dict(Counter(states)),
        "byte_distinct_office_members":len(catalog),"gauge_candidate_members":len(selected),
        "candidate_segments":classifications,"distinct_dated_event_keys":admitted,
        "admitted_segments_with_unspecified_event_year":unresolved_event_year,
        "exact_captures":evidence,"selected_zip_sha256":digest(out.read_bytes()),
        "stage_read":False,"recipient_time_established":False}


if __name__=="__main__":
    print(json.dumps(certify(*map(Path,sys.argv[1:])),indent=2,sort_keys=True))
