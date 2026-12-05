"""Replay evidence semantics, not source retrieval or proof of operational eligibility."""
import csv
from fractions import Fraction
from pathlib import Path

here=Path(__file__).resolve().parent
rows=list(csv.DictReader((here/"EVIDENCE.csv").open()))
sources={line.split("\t")[0] for line in (here/"SOURCES.tsv").read_text().splitlines()}
assert len(rows)==11 and {r["source"] for r in rows}==sources
assert all(r["quality"] in {"indexed_primary_text","indexed_map_reading"} for r in rows)
dates=sorted({r["edition"] for r in rows})
for date in dates:
    states={r["route"]:r["status"] for r in rows if r["edition"]==date and r["route"] in {"I-26","I-40"}}
    if states=={"I-26":"closure_reported","I-40":"closure_reported"}:
        print(f"{date} paired reported closures (reported scopes only)")
for width in ("10","11","12","13"):
    width=Fraction(width)
    tags=[("over_stated_limit" if width>int(r["limit_ft"]) else "not_ruled_out_by_width_alone")
          for r in rows if r["route"]=="I-26" and r["limit_ft"]]
    assert len(tags)==2
    print(f"{width} ft: {' -> '.join(tags)}")
assert len([r for r in rows if r["status"]=="detour_advised"])==2
assert not any(r["status"] in {"traversal_measured","receipt_verified"} for r in rows)
print("11 scoped records; zero end-to-end trips or verified first receipt")
