import subprocess
from pathlib import Path
from hashlib import sha256
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
from zipfile import ZipFile, BadZipFile
from itertools import product
import json

def request(a):
    pil,center,day=a
    stamp=lambda n:f"2023-07-{n:02d}T00:00Z"
    url="https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?"+urlencode(
        dict(pil=pil,center=center,sdate=stamp(day),edate=stamp(day+1),fmt="zip",limit=100))
    base=Path("captures")/f"{pil}-{day}"
    b=base.with_suffix(".body")
    h=base.with_suffix(".headers")
    p=subprocess.run(["curl","-sS","--max-time","25","-D",str(h),"-o",str(b),"-w","%{http_code}",url],capture_output=True)
    row=dict(pil=pil,center=center,day=day,url=url,http=p.stdout.decode(),status="invalid",
             curl_exit=p.returncode,error=p.stderr.decode().strip())
    for k,q in (("body",b),("headers",h)): row[k+"_sha256"]=sha256(q.read_bytes()).hexdigest() if q.is_file() else None
    if p.returncode==0 and row["http"]=="200":
        try:
            with ZipFile(b) as z:
                assert z.testzip() is None
                row["members"]=len(z.infolist())
                row["status"]="ok" if row["members"]<100 else "capped"
        except (OSError, BadZipFile, AssertionError):
            pass
    return row
if __name__=="__main__":
    Path("captures").mkdir()
    axes=(("RVFBTV","KTAR"),("FLWBTV","KBTV"),("FLSBTV","KBTV"))
    plan=[(*x,d) for x,d in product(axes,range(9,13))]
    with ThreadPoolExecutor(max_workers=2) as ex:
        all_rows=list(ex.map(request,plan))
    Path("INDEX.json").write_text(json.dumps(all_rows,indent=2,sort_keys=True)+"\n")
    print([(r["pil"],r["day"],r["status"],r.get("members")) for r in all_rows])
