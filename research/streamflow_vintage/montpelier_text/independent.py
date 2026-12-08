from pathlib import Path
import subprocess,json
from collections import Counter
from datetime import datetime,timedelta
from hashlib import sha256
import re

def cmd(*a):
    return subprocess.check_output(a)
s=Counter()
names=set()
for p in sorted(Path("captures").glob("*.body")):
    found=cmd("zipinfo","-1",str(p)).decode().splitlines() if p.stat().st_size>22 else []
    for n in found:
        assert n not in names
        names.add(n)
        data=cmd("unzip","-p",str(p),n).decode("ascii")
        if ".ER MONV1 " in data:
            s["rvf"]+=1
        if re.search(r"^/MONV1\.[^/]+/ *\r?$",data,re.M):
            s["local"]+=1
assert (len(names),s["rvf"],s["local"])==(121,10,6)
for day,minute,heading,obs,crest,pt in [
    (10,"1508","101516","12.13 ft at Jul-10 10:45 am","19.80","1108"),
    (11,"0755","110759","20.33 ft at Jul-11 03:45 am","20.32","0355"),
]:
    key=f"RVFBTV_202307{day:02d}{minute}.txt"
    d=cmd("unzip","-p",f"captures/RVFBTV-{day}.body",key).decode()
    sec=re.search(r"(?ms)^:Winooski River - Montpelier, VT\s*.*?(?=^:\*{8,}|\Z)",d).group()
    assert f"FGUS51 KTAR {heading}" in d and f"DC202307{day:02d}{pt}" in sec
    assert f":Latest Observed Value: {obs}" in sec and f":Crest {crest}" in sec
    derived=datetime.strptime(f"202307{day:02d}{pt}","%Y%m%d%H%M")+timedelta(hours=4)
    assert derived.strftime("%H%M")==minute
source=cmd("unzip","-p","captures/FLWBTV-10.body","FLWBTV_202307101526.txt").decode()
section=next(b for b in source.split("$$") if "/MONV1." in b)
assert "WGUS41 KBTV 101526" in source
assert "/O.NEW.KBTV.FL.W.0007." in section
assert "At 10:45 AM EDT Monday the stage was 12.1 feet" in section
assert "crest of 19.8 feet" in section
print(json.dumps(dict(archive_members=len(names),forecast_matches=s["rvf"],warning_matches=s["local"],
                      exact_clock_numeric_join=2,local_1526_warning=True),sort_keys=True))
