"""Retrieve only the ten frozen stage partitions after the complete warning freeze."""
from concurrent.futures import ThreadPoolExecutor
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlencode

COMMIT="328e85330dd20b8a656c29e3e327759bdd0f678f"
warning=Path("warning_recovery/CHECK.json")
w=warning.read_bytes()
assert sha256(w).hexdigest()=="677cbb53e4c9f4552d1dc187af9b1ebd867fe1398fc4451cd02353140210cc92"
assert json.loads(w)["covered_product_hours"]==480
plan=Path("REQUEST_PLAN.tsv")
assert sha256(plan.read_bytes()).hexdigest()=="a28b14a29945086d978f307eaba4609154d79b43d6f2fa8ee59f15c227fc24cd"
rows=[r for r in csv.DictReader(plan.open(),delimiter="\t") if r["archive"]=="USGS"]
assert len(rows)==10 and {r["entity"] for r in rows}=={"USGS-12200500/00065/00011"}
root=Path("stage_captures")
root.mkdir()

def fetch(item):
    i,row=item
    name=f"stage-{i:02d}"
    lo,hi=row["start_utc"],row["end_utc"]
    url="https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?"+urlencode({
        "monitoring_location_id":"USGS-12200500","parameter_code":"00065","datetime":lo+"/"+hi,"limit":1000,"f":"json"})
    base=root/name
    headers=base.with_suffix(".headers")
    body=base.with_suffix(".json")
    base.with_suffix(".url").write_text(url+"\n",encoding="ascii")
    x=subprocess.run(["curl","-sS","--max-time","20","-D",str(headers),url,"-o",str(body)],capture_output=True)
    codes=re.findall(rb"(?m)^HTTP/[^ ]+ (\d{3})\b",headers.read_bytes()) if headers.exists() else []
    o=dict(start=lo,end=hi,name=name,url=url,status="invalid",curl_exit=x.returncode,
           http_status=int(codes[-1]) if codes else None,
           diagnostic=x.stderr.decode("utf-8","replace").strip())
    for k,p in (("sha256",body),("headers_sha256",headers)):
        o[k]=sha256(p.read_bytes()).hexdigest() if p.exists() else None
    if x.returncode==0 and o["http_status"]==200:
        try:
            j=json.loads(body.read_bytes())
            n=len(j["features"])
            if j["numberReturned"]==n:
                o.update(returned=n,status="preserved" if n<1000 and not any(l["rel"]=="next" for l in j["links"]) else "capped")
        except (ValueError,KeyError,TypeError):
            pass
    return o

with ThreadPoolExecutor(max_workers=4) as e:
    result=list(e.map(fetch,enumerate(rows,1)))
out=dict(frozen_warning_commit=COMMIT,warning_receipt_sha256=sha256(w).hexdigest(),partitions=result)
(root/"status.json").write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
print(json.dumps([[x["name"],x["status"],x["http_status"],x.get("returned")] for x in result]))
