"""One retry of a failed original URL, preserving original bytes."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile, BadZipFile

root=Path("captures")
index=root/"INDEX.json"
if (root/"first_invalid").exists():
    raise SystemExit("retry already recorded")
rows=json.loads(index.read_bytes())
todo=[r for r in rows if r["status"]=="invalid"]
if not todo:
    raise SystemExit(0)
first=root/"first_invalid"
first.mkdir()
(first/"INDEX.json").write_bytes(index.read_bytes())
def retry(r):
    part=r["partition"]
    files={ext:root/f"{part}.{ext}" for ext in ("url","body","headers")}
    for f in files.values():
        if f.exists():
            (first/f.name).write_bytes(f.read_bytes())
    url=files["url"].read_text().strip()
    assert url==r["url"] and url.startswith("https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?")
    for ext in ("body","headers"):
        files[ext].unlink(missing_ok=True)
    res=subprocess.run(["curl","-sS","--max-time","20","-D",str(files["headers"]),url,"-o",str(files["body"])],capture_output=True)
    r.update(curl_exit=res.returncode,transport_error=res.stderr.decode("utf-8","replace").strip())
    r.pop("members",None)
    for ext in ("body","headers"):
        r[ext+"_sha256"]=sha256(files[ext].read_bytes()).hexdigest() if files[ext].exists() else None
    if res.returncode==0 and files["headers"].exists():
        status=re.findall(rb"(?m)^HTTP/[^ ]+ (\d{3})\b",files["headers"].read_bytes())
        if status[-1:]==[b"200"]:
            try:
                with ZipFile(files["body"]) as z:
                    if z.testzip() is None:
                        r["members"]=len(z.infolist())
                        # If this returned a capped daily parent, the primary plan has not been
                        # fulfilled; abstain pending the predeclared noon split.
                        r["status"]="ok" if r["members"]<100 else "invalid"
            except (BadZipFile,OSError):
                pass
    return [part,r["status"],r.get("members")]
with ThreadPoolExecutor(max_workers=3) as pool:
    print(json.dumps(list(pool.map(retry,todo))))
index.write_text(json.dumps(rows,indent=2,sort_keys=True)+"\n")
