"""Recompute the descriptive field benchmark. No forecast fit or external inputs."""
import csv
from datetime import date, timedelta
from fractions import Fraction
from pathlib import Path
from statistics import median
import json

with Path(__file__).with_name("daily.csv").open(newline="") as f:
    rows = {date.fromisoformat(r[0]): tuple(Fraction(v) if v else None for v in r[1:])
            for r in list(csv.reader(f))[1:]}
days = sorted(rows)
assert days == [date(1992, 5, 16) + timedelta(days=i) for i in range(46)]
assert rows[days[0]] == (Fraction(43,10), Fraction(58,10), None, 22)
assert all(v is not None and v >= 0 for d in days[1:] for v in rows[d])
out = {}
for i, site in [(2,"ARS521"), (3,"ARS526")]:
    values = [(d, rows[d][i]) for d in days if rows[d][i] is not None]
    peak = max(values, key=lambda pair: pair[1])
    ae = [abs(rows[d][i]-rows[d-timedelta(days=1)][i]) for d in days[2:]]
    assert len(ae) == 44
    out[site] = dict(available=len(values), peak_date=peak[0].isoformat(),
                     maximum_daily_mean_cfs=float(peak[1]), persistence_mae_cfs=float(sum(ae)/len(ae)),
                     persistence_median_ae_cfs=float(median(ae)),
                     largest_two_changes_fraction_of_absolute_error=float(sum(sorted(ae)[-2:])/sum(ae)))
out["reported_dry_at_both_gauges"] = {
    "dates":"1992-06-10 through 1992-06-18", "days": 9,
    "begin_and_end_cfs":[[int(v) for v in rows[date(1992,6,k)][2:]] for k in (10,18)]}
assert all(rows[date(1992,6,k)][:2] == (0,0) for k in range(10,19))
out["two_gauge_rain_depth_sums_mm"] = [float(sum(rows[d][i] for d in days)) for i in (0,1)]
print(json.dumps(out, indent=2, sort_keys=True))
