"""Deterministic documentary footprint audit; no point or outcome data."""
import csv
import json
from fractions import Fraction
from pathlib import Path

root = Path(__file__).resolve().parent
rows = list(csv.DictReader((root / 'table4.csv').open()))
assert len(rows) == len({r['report_group'] for r in rows}) == 9
data = {r['report_group']: (int(r['reach_miles']), int(r['hwm_count'])) for r in rows}
assert all(m > 0 and h > 0 for m, h in data.values())
miles, marks = map(sum, zip(*data.values()))
density = {k: Fraction(h, m) for k, (m, h) in data.items()}
low, high = min(density, key=density.get), max(density, key=density.get)
largest = sorted(data, key=lambda k: -data[k][1])[:2]
pooled = Fraction(marks, miles)
unweighted = sum(density.values()) / len(data)
ratio = density[high] / density[low]
share = Fraction(sum(data[k][1] for k in largest), marks)
assert (miles, marks) == (1297, 452)
# Cross-check grouped subtotals and exact cross-products independently.
assert sum([171 + 99, 131 + 68, 131 + 37 + 23, 403, 234]) == miles
assert sum([46 + 34, 33 + 34, 43 + 8 + 19, 106, 129]) == marks
assert all(8*m <= 37*h and 23*h <= 19*m for m, h in data.values())
assert share * 452 == 235 and ratio * (23*8) == 19*37
assert sum((density[k] * data[k][0] for k in data), Fraction(0)) == marks
out = dict(report_groups=len(rows), event_count=1, table_miles=miles, table_marks=marks,
           density_marks_per_100_miles={k: round(float(v*100), 6) for k, v in density.items()},
           min_group=low, max_group=high, max_over_min=str(ratio),
           pooled_per_100_miles=round(float(pooled*100), 6),
           unweighted_group_mean_per_100_miles=round(float(unweighted*100), 6),
           top_two_mark_share=str(share), admitted_decision_time_features=0)
print(json.dumps(out, indent=2, sort_keys=True))
