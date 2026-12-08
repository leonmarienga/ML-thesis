"""Replay the typed documentary timeline, not an accounting ledger."""
from pathlib import Path
from datetime import date
import csv
import json

with (Path(__file__).resolve().parent/'timeline.csv').open() as f:
    rows=list(csv.DictReader(f))
day=date.fromisoformat
assert len(rows)==7 and len({r['reported_date'] for r in rows})==7
assert [r['reported_date'] for r in rows]==sorted(r['reported_date'] for r in rows)
start=day(rows[0]['shown_start'])
prior_end=None
end_deltas=[]
end_notices=[]
levels=[]
deltas=[]
for row in rows:
    if row['shown_end']:
        assert day(row['shown_start'])==start
        d=day(row['shown_end'])
        if prior_end is not None:
            end_deltas.append((d-prior_end).days)
            end_notices.append((prior_end-day(row['reported_date'])).days)
        prior_end=d
    if row['estimate_level_usd']:
        levels.append(int(row['estimate_level_usd']))
    if row['estimate_increment_usd']:
        deltas.append(int(row['estimate_increment_usd']))
assert end_deltas==[152,-12,30,30,30]
assert end_notices==[10,80,18,29,8]
assert levels==[20_000_000,27_200_000,35_000_000]
assert all(b-a==d for a,b,d in zip(levels,levels[1:],deltas))
assert prior_end and (prior_end-day(rows[0]['shown_end'])).days==sum(end_deltas)==230
out=dict(printed_rows=len(rows),shown_cost_levels=len(levels),shown_periods=sum(bool(r['shown_end']) for r in rows),
         level_sum_wrong_usd=sum(levels),latest_shown_estimate_usd=levels[-1],
         increase_across_shown_estimates_usd=sum(deltas),
         ambiguity_days_before_preceding_shown_projected_end=end_notices,
         delta_projected_end_days=end_deltas,admitted_signed_deltas=0,admitted_decision_time_rows=0)
print(json.dumps(out,indent=2))
