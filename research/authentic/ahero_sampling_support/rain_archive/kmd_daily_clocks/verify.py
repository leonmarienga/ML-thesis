import csv
from datetime import datetime, timedelta
from pathlib import Path

hour = timedelta(hours=1)
rows = list(csv.DictReader(Path(__file__).with_name("clock_ledger.csv").open()))
assert len(rows) == len({r["source_pdf"] for r in rows}) == 4
prev = None
for r in rows:
    issue, start, end, a, b = (datetime.fromisoformat(r[k]) for k in (
        "nominal_issue_utc", "forecast_start_utc", "forecast_end_utc",
        "observation_start_utc", "observation_end_utc"))
    assert a < b < issue < start < end
    assert end-start == b-a == 24*hour
    assert start-issue == issue-b == 6*hour
    if prev is not None:
        assert prev == a
    prev = b
    midnight = a.replace(hour=0) + 24*hour
    assert (midnight-a, b-midnight) == (18*hour, 6*hour)
    assert r["public_receipt"] == "unverified"
    assert r["chart_depths"] == "not_transcribed"
print("4 editions; 4 contiguous observation intervals; 18/6 UTC overlap; no scoring.")
