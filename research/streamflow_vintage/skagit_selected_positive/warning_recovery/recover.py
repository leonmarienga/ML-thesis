"""One final exact-URL attempt for the three remaining public archive gaps."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile, BadZipFile

index=json.loads(Path("prior/captures/INDEX.json").read_bytes())
expected={"FLWSEW_2021111600_2021111700","FLWSEW_2021111800_2021111900","FLWSEW_2021111900_2021112000"}
rows=[r for r in index if r["status"]=="invalid"]
assert {r["partition"] for r in rows}==expected
root=Path("recovery_attempt")
root.mkdir()
def request(r):
    part=r["partition"]; url=r["url"]
    assert url==(Path("prior/captures")/(part+".url")).read_text().strip()
    assert url.startswith("https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?")
    f={k:root/(part+"."+k) for k in ("url","body","headers")}
    f["url"].write_text(url+"\n",encoding="ascii")
    result=subprocess.run(["curl","-sS","--max-time","20","-D",str(f["headers"]),url,"-o",str(f["body"])],capture_output=True)
    statuses=re.findall(rb"(?m)^HTTP/[^ ]+ (\d{3})\b",f["headers"].read_bytes()) if f["headers"].exists() else []
    record=dict(partition=part,parent=None,url=url,curl_exit=result.returncode,status="invalid",http_status=int(statuses[-1]) if statuses else None,
                transport_error=result.stderr.decode("utf-8","replace").strip())
    for k in ("body","headers"):
        record[k+"_sha256"]=sha256(f[k].read_bytes()).hexdigest() if f[k].exists() else None
    if result.returncode==0 and record["http_status"]==200:
        try:
            with ZipFile(f["body"]) as z:
                if z.testzip() is None:
                    record["members"]=len(z.infolist())
                    record["status"]="ok" if record["members"]<100 else "capped"
        except (OSError,BadZipFile):
            pass
    return record
with ThreadPoolExecutor(max_workers=3) as pool:
    records=list(pool.map(request,rows))
(root/"INDEX.json").write_text(json.dumps(records,indent=2,sort_keys=True)+"\n")
print(json.dumps([[r["partition"],r["http_status"],r["status"],r.get("members")] for r in records]))
