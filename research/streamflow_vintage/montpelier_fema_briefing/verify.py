from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
from tempfile import TemporaryDirectory
from pathlib import Path
from hashlib import sha256
import csv,json,subprocess,sys

def read(n):
    return list(csv.DictReader(Path(n).read_text().splitlines(),delimiter="\t"))
f=Path(sys.argv[1] if len(sys.argv)==2 else "BRIEF.pdf")
assert f.stat().st_size==2428732
assert sha256(f.read_bytes()).hexdigest()==Path("SOURCE_SHA256.txt").read_text().split()[0]
def call(*args):
    return subprocess.check_output(args,text=True)
cover=call("pdftotext","-f","1","-l","1",str(f),"-")
assert "8:30 a.m. ET" in cover and "Tuesday, July 11, 2023" in cover
info=call("pdfinfo","-rawdates",str(f))
metadata="D:20230711085818-04'00'"
assert info.count(metadata)==2
hashes={
    "011":"72184a9e7cd772a29ee6f86e0ed0ac3f15d5c3b87578f01151715976c8a116a6",
    "014":"e5aacb65ebf755afd47a74373856ff9984de2d2e34aab35b9456d091e8a2b710",
    "017":"993cd6406ab2ba8348fbfa9f1fdb6abf5921cf7874e13860ecca9b15197128c8"}
panels={p["NWS_id"]:p for p in read("PANELS.tsv")}
assert set(panels)=={"MONV1","CENV1","ESSV1"}
m=panels["MONV1"]
assert (m["image_index"],m["latest_stage_ft"],m["latest_local_EDT"])==("017","20.58","05:45")
assert panels["CENV1"]["latest_stage_ft"]=="15.75" and panels["CENV1"]["image_index"]!="017"
with TemporaryDirectory() as t:
    stem=Path(t)/"img"
    call("pdfimages","-f","8","-l","8","-png",str(f),str(stem))
    for n,want in hashes.items():
        assert sha256(Path(f"{stem}-{n}.png").read_bytes()).hexdigest()==want
clock={}
for r in read("CLOCKS.tsv"):
    label=datetime.fromisoformat(r["label"])
    alt=label if label.tzinfo else label.replace(tzinfo=ZoneInfo("America/New_York"))
    manual=label if label.tzinfo else label.replace(tzinfo=timezone(-timedelta(hours=4)))
    assert alt.utcoffset()==manual.utcoffset()==-timedelta(hours=4)
    utc=alt.astimezone(timezone.utc)
    assert utc.isoformat().replace("+00:00","Z")==r["utc"]
    clock[r["kind"]]=utc
assert len(clock)==6
s=lambda a,b: int((clock[b]-clock[a]).total_seconds())
assert clock["nws_issue"]<clock["obs_label"]<clock["graph_created"]<clock["fema_cover"]<clock["pdf_creation"]
first=datetime(2023,7,10,15,8,tzinfo=timezone.utc)
assert s("pdf_creation","pdf_modified")==0
print(json.dumps(dict(panel_hashes_verified=3,issue_change_minutes=int((clock["nws_issue"]-first).total_seconds()/60),
    issue_to_obs_minutes=s("nws_issue","obs_label")//60,issue_to_graph_minutes=s("nws_issue","graph_created")//60,
    graph_to_cover_minutes=s("graph_created","fema_cover")//60,cover_to_pdf_property_seconds=s("fema_cover","pdf_creation"),
    exact_release_times=0,exact_receipts=0),indent=2,sort_keys=True))
