from pathlib import Path
import csv
import hashlib
from datetime import datetime, timezone, timedelta
import re
import sys

root = Path(__file__).resolve().parent
edt = timezone(timedelta(hours=-4))
utc = timezone.utc
cut = datetime(2018,5,27,23,0,tzinfo=utc)
prefix = "20180527"
links = (root/"INDEX_EXCERPTS.txt").read_text()
ids = sorted(set(re.findall(r'pid=(20180527(?:21|22|23)\d{2}-KLWX-NWUS51-LSRLWX)', links)))
assert len(ids) == 10
selected = [k for k in ids if k[:12] > "201805272200"][:6]
assert len(selected) == 5
hashes = {name[:-4]: digest for digest, name in
          (line.split() for line in (root/"SOURCE_SHA256.txt").read_text().splitlines())}
assert set(selected) == set(hashes)
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["product_id", "event_utc", "issue_prose_utc", "issue_wmo_utc",
            "matches_case", "issue_based_status", "receipt"])
for pid in selected:
    raw = (root/f"{pid}.txt").read_bytes()
    assert hashlib.sha256(raw).hexdigest() == hashes[pid]
    lines = raw.decode("ascii").splitlines()
    assert lines[2] == "LSRLWX" and lines[4] == "PRELIMINARY LOCAL STORM REPORT"
    header = re.fullmatch(r"NWUS51 KLWX (27\d{4})", lines[1])
    assert header and sum(bool(re.match(r"^\d{4} [AP]M ",s)) for s in lines)==1
    addr, date = lines[12:14]
    issue = datetime.strptime(lines[6],"%I%M %p EDT %a %b %d %Y").replace(tzinfo=edt).astimezone(utc)
    wmo = datetime.strptime("201805"+header[1],"%Y%m%d%H%M").replace(tzinfo=utc)
    index = datetime.strptime(pid[:12],"%Y%m%d%H%M").replace(tzinfo=utc)
    occurrence = datetime.strptime(date[:10]+" "+addr[:7],"%m/%d/%Y %I%M %p").replace(tzinfo=edt).astimezone(utc)
    assert occurrence <= min(issue,wmo)
    matches = (addr[12:29].strip() in ("FLOOD","FLASH FLOOD") and
               addr[29:52].strip() == "ELLICOTT CITY" and
               re.search(r"\bHOWARD\s+MD\b", date) is not None)
    if issue != wmo or issue != index:
        status = "clock_conflict"
    elif not matches:
        status = "outside_case"
    elif issue > cut:
        status = "after_cutoff"
    else:
        status = "passes_issue_only"
    w.writerow([pid, occurrence.isoformat(), issue.isoformat(), wmo.isoformat(),
                int(matches),status,"unknown"])
