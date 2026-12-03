"""Embed two disclosure tiers from two pinned evidence ledgers."""
import csv
from hashlib import sha256
import json
from pathlib import Path
import sys

def load(path, blob, delimiter):
    from hashlib import sha1
    data = path.read_bytes()
    got = sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if got != blob:
       raise ValueError(f"Source blob mismatch: {path.name}")
    return list(csv.DictReader(data.decode().splitlines(),delimiter=delimiter))

def main(src, dest):
    rows = load(src/"WARNING_LEDGER.csv","a502fca58a1b45e8687ba70d563245fd35946f05",",")
    events = load(src/"SOURCE_TIMES.tsv","1d18aba567be079fee25b982e5d8a7282302c4af","\t")
    payload = {"evidence_commit":"517244c4a611d67f27e089dcf1c2b985024d1ec2",
               "products":rows,"retrospective_events":events}
    template=Path(__file__).with_name("viewer.template.html").read_text()
    marker="@@EVIDENCE@@"
    assert template.count(marker)==1 and len(rows)==12 and len(events)==6
    safe_json=json.dumps(payload,ensure_ascii=True,separators=(",",":"),sort_keys=True).replace("<","\\u003c")
    raw=template.replace(marker,safe_json).encode()
    dest.write_bytes(raw)
    print(sha256(raw).hexdigest())
if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))
