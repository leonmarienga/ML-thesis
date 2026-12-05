"""Check the four reproducible manuscript evidence rows against kernel outputs."""
import json,sys
from hashlib import sha256
from pathlib import Path

source=Path(sys.argv[1]).read_bytes()
assert sha256(source).hexdigest()=="a182045c731b4d06260db93c7c2b07cc72747cda1c60a074cecf692831a208e7"
appendix=source.decode().split("## Appendix T Geographic support and service thresholds",1)[1]
rows=[r for r in appendix.splitlines() if r.startswith("| RQ")]
assert len(rows)==4
nb=json.loads(Path(__file__).with_name("Appendix_T.executed.ipynb").read_text())
outputs={c["id"]:"".join("".join(o["text"]) for o in c.get("outputs",[])) for c in nb["cells"]}
pairs=[
    ("funding",("USGS-002",)),
    ("survey",("128","165.6503")),
    ("swath",("1.008","0.612","1.167","2.753")),
    ("dispatch",("80–100%","50–70%")),
]
for row,(cell,terms) in zip(rows,pairs):
    assert all(t in row and t in outputs[cell] for t in terms),(cell,row)
assert "zero eligible labels" in outputs["funding"] and "neither the Northridge nor Missouri" in rows[0]
assert "576 display rows at each of three widths" in outputs["offline-receipt"]
print("PASS: nine result anchors across four exact Table T1 rows, plus funding and browser scope.")
