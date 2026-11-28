"""Fetch exactly the frozen NICC index filenames and build auditable observations."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
from urllib.parse import urlsplit
from personnel import NUM, REGIONS, TABLE, parse
INDEX_SHA="30db5590ccb781925c4b4d618c4dc3bb132e0b2e35873e58f82e5c2fc6ee1b16"
# Secondary reading on fixed dates uses a separate extraction order and fixed field count.
AUDIT_DAYS={f"{y}-{m}-15" for y in (2022,2024) for m in ("08","09","10")}

def layout(path, mode):
    return subprocess.check_output(["pdftotext","-f","1","-l","1",mode,str(path),"-"],timeout=10).decode("utf-8")

def independent(path):
    lines=layout(path,"-raw").split("\f")[0].splitlines()
    table=lines[lines.index(TABLE)+1:]
    if not any(y=="Total" for y in table[:12]) or table[:12].count("Personnel")<2:
        raise ValueError("raw_header")
    found={}
    for line in table:
        bits=line.split()
        if not bits or bits[0] not in REGIONS:
            continue
        if bits[0] in found or len(bits)!=8 or not all(re.fullmatch(NUM,x) for x in bits[1:7]):
            raise ValueError("raw_columns")
        found[bits[0]]=int(bits[6].replace(",",""))
    if set(found)!=set(REGIONS):
        raise ValueError("raw_regions")
    return found

def row_job(pdfdir,acquire,r):
    d=r["report_date"]
    row={"report_date":d,"candidate_count":r["candidate_count"],"url":r["candidate_urls"],
         "pdf_sha256":"","state":"","reason":"","audit_raw":"","metadata":{}}
    if row["candidate_count"]!="1":
        row["state"]="no_index_link" if row["candidate_count"]=="0" else "ambiguous_index_links"
        return row,{}
    p=pdfdir/f"{d}.pdf"
    u=urlsplit(row["url"])
    if u.scheme!="https" or u.netloc!="www.nifc.gov" or not u.path.lower().endswith(".pdf"):
        raise ValueError("nonallowlisted_template_url")
    if not p.exists() and acquire:
        tmp=p.with_suffix(".tmp")
        proc=subprocess.run(["curl","-fsS","--retry","1","--max-time","28","--max-filesize","3000000",row["url"],"-o",str(tmp)],
                            capture_output=True,timeout=63)
        if proc.returncode==0 and tmp.read_bytes().startswith(b"%PDF-"):
            tmp.replace(p)
        else:
            tmp.unlink(missing_ok=True)
    if not p.exists():
        row["state"]="missing_pdf"
        return row,{}
    row["pdf_sha256"]=sha256(p.read_bytes()).hexdigest()
    try:
        meta,values=parse(layout(p,"-layout"),d)
        if d in AUDIT_DAYS:
            if independent(p)!=values:
                raise ValueError("raw_disagreement")
            row["audit_raw"]="pass"
    except (ValueError,subprocess.SubprocessError) as e:
        row["state"]="quarantined"
        row["reason"]=str(e)
        return row,{}
    row["state"]="observed"
    row["metadata"]=meta
    return row,values

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("index",type=Path);ap.add_argument("pdfdir",type=Path);ap.add_argument("out",type=Path)
    ap.add_argument("--acquire",action="store_true");a=ap.parse_args()
    if sha256(a.index.read_bytes()).hexdigest()!=INDEX_SHA:
        ap.error("frozen index does not match")
    with a.index.open(newline="") as f:
        rows=list(csv.DictReader(f))
    a.pdfdir.mkdir(exist_ok=True);a.out.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=6) as pool:
        results=list(pool.map(lambda r:row_job(a.pdfdir,a.acquire,r),rows))
    with (a.out/"source-ledger.jsonl").open("w",encoding="utf-8") as f:
        for row,_ in results:
            print(json.dumps(row,sort_keys=True),file=f)
    with (a.out/"personnel.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(["report_date","gacc","personnel"])
        for row,values in results:
            for region in REGIONS:
                if region in values:
                    w.writerow([row["report_date"],region,values[region]])

if __name__=="__main__":
    main()
