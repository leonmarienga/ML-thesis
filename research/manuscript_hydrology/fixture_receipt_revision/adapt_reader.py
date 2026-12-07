"""Advance the pinned illustrated reader by one explicitly scoped edition."""
from pathlib import Path
import sys

old, new=map(Path,sys.argv[1:])
text=old.read_text()
changes={
    '6c089c750b161ad2c1ed828e3f38a60fba612aee07d7909b9fba34608c2ddcbe':
        '86fc4c8779623fa198d3afd4e2e949a283997afd8dce25d45c8ba9403a87f56d',
    'Gauge sampling and allocation objectives revision, 7 December 2026 (supervisor-review candidate; not formal submission)':
        'Reference sensitivity and durable review revision, 8 December 2026 (supervisor-review candidate; not formal submission)',
    'pagetitle=Gauge sampling and allocation objectives':
        'pagetitle=Reference sensitivity and durable review',
    '            "\\n- **Q1.** Follow-up source admission and fictional control results"':
        '            "\\n- **T23.** Archived rainfall on the Ahero bridge-proxy catchment"\n'
        '            "\\n- **Q1.** Follow-up source admission and fictional control results"',
}
for a,b in changes.items():
    assert text.count(a)==1,a
    text=text.replace(a,b)
with new.open("x",encoding="utf-8") as f:
    f.write(text)
