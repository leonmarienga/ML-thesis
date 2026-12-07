"""Collect only warning products in the committed Skagit plan."""
import csv
from datetime import datetime, timedelta
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from urllib.parse import urlencode
from zipfile import ZipFile, BadZipFile

root = Path("captures")
root.mkdir(exist_ok=False)
rows = []

def capture(pil, lo, hi, parent=None):
    stamp = lambda d: d.strftime("%Y-%m-%dT%H:%MZ")
    part = f"{pil}_{lo:%Y%m%d%H}_{hi:%Y%m%d%H}"
    base = root / part
    url = "https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?"+urlencode(
        [("pil",pil),("center","KSEW"),("sdate",stamp(lo)),("edate",stamp(hi)),("fmt","zip"),("limit",100)])
    base.with_suffix(".url").write_text(url+"\n", encoding="ascii")
    body, headers = (base.with_suffix(ext) for ext in (".body",".headers"))
    r = subprocess.run(["curl","-sS","--max-time","20","-D",str(headers),url,"-o",str(body)],capture_output=True)
    rec = dict(partition=part,parent=parent,url=url,curl_exit=r.returncode,status="invalid",
               transport_error=r.stderr.decode("utf-8","replace").strip())
    rec.update({f"{kind}_sha256":sha256(p.read_bytes()).hexdigest() if p.exists() else None
                for kind,p in (("body",body),("headers",headers))})
    if r.returncode==0 and headers.exists() and any(line.split()[1:2]==[b"200"]
        for line in headers.read_bytes().splitlines() if line.startswith(b"HTTP/")):
        try:
            with ZipFile(body) as z:
                assert z.testzip() is None
                rec["members"]=len(z.infolist())
                rec["status"]="capped" if rec["members"]>=100 else "ok"
        except (BadZipFile, AssertionError, OSError):
            pass
    rows.append(rec)
    if rec["status"]=="capped" and parent is None:
        mid=lo+timedelta(hours=12)
        for a,b in [(lo,mid),(mid,hi)]:
            capture(pil,a,b,part)

with open("REQUEST_PLAN.tsv",encoding="ascii") as src:
    allowed=[r for r in csv.DictReader(src,delimiter="\t") if r["archive"]=="IEM"]
assert len(allowed)==20 and {r["entity"] for r in allowed}=={"FLWSEW/KSEW","FLSSEW/KSEW"}
for r in allowed:
    capture(r["entity"].split("/")[0],datetime.fromisoformat(r["start_utc"]),datetime.fromisoformat(r["end_utc"]))
(root/"INDEX.json").write_text(json.dumps(rows,indent=2,sort_keys=True)+"\n")
print(json.dumps([(r["partition"],r["status"],r.get("members")) for r in rows]))
