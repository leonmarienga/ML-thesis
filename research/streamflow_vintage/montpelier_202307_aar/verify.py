from datetime import datetime, timezone, timedelta
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zoneinfo import ZoneInfo
from collections import Counter
import csv,json,sys,subprocess
from itertools import product

def rows(path):
    return list(csv.DictReader(Path(path).read_text().splitlines(),delimiter="\t"))

def received(r):
    return (r["kind"]=="recipient_receipt" and r["received"]=="1" and
            all(r[k] for k in ("artifact","recipient","date","local","basis","utc"))
            and r["basis"] in {"EDT-explicit","UTC-explicit"})

def elapsed(x,y):
    return int((y-x).total_seconds()//60)

def bare(source,page):
    result=subprocess.check_output(["pdftotext","-f",str(page),"-l",str(page),str(source),"-"],text=True)
    return " ".join(result.replace("\u200b","").split())

def hashfile(p):
    return sha256(p.read_bytes()).hexdigest()

directory=Path(sys.argv[1] if len(sys.argv)==2 else ".")
pins=rows("SOURCE_PINS.tsv")
for p in pins:
    f=directory/p["name"]
    assert f.stat().st_size==int(p["bytes"]) and hashfile(f)==p["sha256"]
original,updated=[directory/p["name"] for p in pins]
pages=(34,35,37,38)
page_hashes={}
for p in pages:
    a,b=bare(original,p),bare(updated,p)
    assert a==b
    page_hashes[str(p)]=sha256(a.encode()).hexdigest()
assert all(s in bare(original,37) for s in ("Vermont State Emergency Operations Center","EM briefs"))
assert "NWSChat" in bare(original,38)
image_hashes={
    (34,"001"):"0f72063ad5af02e889951af31cea4aa94fd3c5b18ada42c78f89d300af4739fe",
    (35,"000"):"5fb7598794ecdf5448953756c7986f21b105c88c7139ad767045c2a864441234"}
with TemporaryDirectory() as tmp:
    for i,(f,(p,n)) in enumerate(product((original,updated),image_hashes)):
        prefix=Path(tmp)/str(i)
        subprocess.run(["pdfimages","-f",str(p),"-l",str(p),"-png",str(f),str(prefix)],check=True)
        assert hashfile(Path(f"{prefix}-{n}.png"))==image_hashes[p,n]
ledger=rows("CLOCKS.tsv")
hist=Counter(r["kind"] for r in ledger)
assert len(set(r["key"] for r in ledger))==len(ledger)==8
assert all(not received(r) for r in ledger)
clocks={}
for r in ledger:
    if r["basis"].startswith("EDT-"):
        local=datetime.fromisoformat(r["date"]+"T"+r["local"]).replace(tzinfo=ZoneInfo("America/New_York"))
        assert local.utcoffset()==timedelta(hours=-4)
        utc=local.astimezone(timezone.utc)
        assert utc.strftime("%Y-%m-%dT%H:%M:%SZ")==r["utc"]
        clocks[r["key"]]=utc
    else:
        assert not r["utc"]
# Functional tests on invented records only.
v=dict(kind="recipient_receipt",received="1",artifact="fixture-v1",recipient="fixture-eoc",
       date="2023-07-10",local="15:55",basis="UTC-explicit",utc="2023-07-10T15:55:00Z")
assert received(v)
tests=dict(artifact="",recipient="",utc="",basis="date-only",received="0",kind="graphic_creation_label")
assert all(not received({**v,k:x}) for k,x in tests.items())
print(json.dumps(dict(exact_recipient_clocks=0,independent_events=0,typed_rows=len(ledger),
    kinds=hist,normal_page_text_hashes=page_hashes,
    observation_to_issue_min=elapsed(clocks["obs"],clocks["issue"]),
    issue_to_graph_min=elapsed(clocks["issue"],clocks["render"]),
    observation_to_graph_min=elapsed(clocks["obs"],clocks["render"]),
    image_byte_matches=len(image_hashes),positive_fixture=1,rejected_fixtures=len(tests)),indent=2,sort_keys=True))
