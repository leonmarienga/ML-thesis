"""Verify bulletin header times separately from the frozen decoded attributes."""
import csv
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

DBF_CSV = "fd1e0d7bd3c8d9f45f4585578abc63ea090bbf38c35b2d23bccce25e10f06e66"
OBJECTS = (
    (2, "0824", "0824", "RBG98E", "1fc3e37e7af22b1fab0e59f835e83a2fb5d618ccc0840760e9d2db45c9e6aca6"),
    (3, "0824", "0824", "RBG99E", "2ddbc36b9a2394dfa2416798643b1233c5b2edab4337117d65dc5ed6834a25ba"),
    (2, "1930", "1931", "RBG98E", "ff5b492390db1181432513295503fa9c7e5a6c5df1baf9a18ce7beba569f80b7"),
    (3, "1930", "1931", "RBG99E", "ef26914828f6a95a5189585fb5b11de1eb37ae2f486e7e66ad758e6637e0cc7e"),
)
DAY = "20240925"
FMT = "%Y%m%d%H%M"


def utc(s):
    return datetime.strptime(s, FMT).replace(tzinfo=timezone.utc)


def read(path, attrs):
    assert hashlib.sha256(attrs.read_bytes()).hexdigest() == DBF_CSV
    with attrs.open(newline="") as fp:
        csv_rows = list(csv.DictReader(fp))
    rows = []
    for day, issued, decoded, pil, dig in OBJECTS:
        pid = DAY+issued+"-KWNH-MENU98-"+pil
        raw = (path/(pid+".txt")).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == dig
        text = raw.decode("ascii").replace("\r\n","\n")
        head = re.search(r"^MENU98 KWNH (\d{6})\n(RBG9[89]E)\s*\n\s*Day ([23]) ", text, re.M)
        assert head and head.groups() == ("25"+issued,pil,str(day))
        clock = re.search(r"^(\d{3,4}) ([AP]M) EDT Wed Sep 25 2024$",text,re.M)
        assert clock
        local = datetime.strptime("20240925 "+clock.group(1)+" "+clock.group(2),"%Y%m%d %I%M %p")
        assert (local + timedelta(hours=4)).strftime(FMT) == DAY+issued
        valid = re.search(r"^Valid (\d\d)Z \w{3} Sep (\d\d) 2024 - (\d\d)Z \w{3} Sep (\d\d) 2024$",text,re.M)
        assert valid
        start, end = ("202409"+valid[i+1]+valid[i]+"00" for i in (1,3))
        keyed=[r for r in csv_rows if r["DAY"]==str(day) and r["PRODISS"]==DAY+decoded
               and r["ISSUE"]==start and r["EXPIRE"]==end]
        assert keyed and all(r["TYPE"]=="E" for r in keyed)
        assert len({r["CYCLE"] for r in keyed})==1
        cutoff = utc(DAY+issued)
        rows.append(dict(id=pid, sha256=dig, bulletin_header=DAY+issued, bulletin_body_utc=DAY+issued,
                         decoded_prodiss=DAY+decoded, cycle=keyed[0]["CYCLE"], day=day,
                         valid_start=start, valid_end=end, decoded_layer_rows=len(keyed),
                         offset_minutes=(utc(DAY+decoded)-cutoff)//timedelta(minutes=1),
                         phase="clock-only; product equivalence and receipt unverified"))
    return rows


if __name__ == "__main__":
    print(json.dumps(read(Path(sys.argv[1]),Path(sys.argv[2])),indent=2))
