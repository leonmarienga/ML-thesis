"""Adapt only the source and presentation pins of the prior Word builder."""
from pathlib import Path
import sys

parent, target = map(Path,sys.argv[1:])
s=parent.read_text()
changes=(
    ("6c089c750b161ad2c1ed828e3f38a60fba612aee07d7909b9fba34608c2ddcbe","86fc4c8779623fa198d3afd4e2e949a283997afd8dce25d45c8ba9403a87f56d"),
    ("Gauge sampling and allocation objectives revision, 7 December 2026","Reference sensitivity and durable review revision, 8 December 2026"),
    ("Gauge sampling and allocation objectives revision for supervisor review","Reference sensitivity and durable review revision for supervisor review"),
    ('            "\\n- **Q1.** Follow-up source admission and fictional control results"', '            "\\n- **T23.** Archived rainfall on the Ahero bridge-proxy catchment"\n            "\\n- **Q1.** Follow-up source admission and fictional control results"'),
    ('len(doc.tables)==33','len(doc.tables)==34'),
    ('"tables":33','"tables":34'),
)
for a,b in changes:
    assert s.count(a)==1,a
    s=s.replace(a,b)
with target.open("x",encoding="utf-8") as f:
    f.write(s)
