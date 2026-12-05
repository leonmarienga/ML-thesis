"""Replay a deliberately bounded NWS product clock screen."""
from datetime import datetime, timedelta, timezone
from pathlib import Path
import csv, hashlib, re, sys

home = Path(__file__).resolve().parent
rows = [
    ("meg-13","202112132208","KMEG","NOUS44","PNSMEG",1293083,
     "Tornado in #1 Newbern to Paris Landing","SW Newbern","Paris Landing","segment"),
    ("pah-15","202112152158","KPAH","NOUS43","PNSPAH",1290283,
     "lONG TRACK TORNADO ACROSS WESTERN KENTUCKY","southwest of Cayce","northeast of Bremen","segment"),
    ("meg-16","202112162202","KMEG","NOUS44","PNSMEG",1326700,
     "4: Tornado From Craighead County to Obion County","Bay / Craighead County","Samburg / Obion County","support equivalence unverified"),
    ("ohx-28","202112281540","KOHX","NOUS44","PNSOHX",1293083,
     "#1 Newbern TN to Elkton KY","Newbern / Dyer County","Elkton / Todd County","named endpoints align"),
]
pins = dict((name, sha) for sha,name in
            (line.split() for line in (home/"SHA256SUMS").read_text().splitlines()))
assert set(pins)=={f"raw/{r[0]}.txt" for r in rows}
assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest() == "7cf5ad40bd6bbbcef264b9d709fe1f87de468b08fdb78051239ff14ac0580e42"
with open(sys.argv[1], newline="") as f:
    dat = {(r["snapshot_utc_midnight"],int(r["id"])):r for r in csv.DictReader(f,delimiter="\t")}
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(("product","issue_utc","dat_id","miles","support","cutoff_utc","issued_by_cutoff","dat_present","dat_miles","recipient_availability"))
for name,ymdt,office,wmo,pil,oid,heading,start,end,scope in rows:
    path = "raw/"+name+".txt"
    b = (home/path).read_bytes()
    assert hashlib.sha256(b).hexdigest()==pins[path], path
    s = b.decode()
    date = datetime.strptime(ymdt,"%Y%m%d%H%M").replace(tzinfo=timezone.utc)
    assert re.search(rf"(?m)^{wmo} {office} {ymdt[6:]} *$",s)
    assert re.search(rf"(?m)^{pil} *$",s)
    local = date-timedelta(hours=6)
    fmt = "%I%M %p %a %b %d %Y"
    txt = local.strftime(fmt).lstrip("0").replace(local.strftime("%p"),local.strftime("%p")+" CST")
    assert txt in s
    marker = re.search(rf"(?im)^\.{re.escape(heading)}",s)
    assert marker, name
    section = s[marker.start():].split("\n.",1)[0]
    assert re.search(rf"(?im)^Start location:\s*[^\n]*{re.escape(start)}",section)
    assert re.search(rf"(?im)^End location:\s*[^\n]*{re.escape(end)}",section)
    x, = re.findall(r"(?im)^Path length /statute/:\s*(\d+(?:\.\d+)?) miles",section)
    for day in ["2021-12-12","2021-12-17","2022-01-01"]:
        r = dat[day,oid]
        cutoff = datetime.fromisoformat(day).replace(tzinfo=timezone.utc)
        w.writerow([name,date.isoformat(),oid,x,scope,day,int(date<=cutoff),r["present"],r["length"],"unknown"])
