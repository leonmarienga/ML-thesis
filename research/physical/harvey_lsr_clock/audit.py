import csv
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal
import json
from pathlib import Path
from zoneinfo import ZoneInfo

base=Path(__file__).resolve().parent
with (base/'rows.csv').open() as f:
    rows=list(csv.DictReader(f))
issue=datetime(2017,8,28,18,41,tzinfo=ZoneInfo('America/Chicago')).astimezone(timezone.utc)
assert issue.isoformat()=='2017-08-28T23:41:00+00:00'
def event(row):
    return datetime.fromisoformat(row['event_local']).replace(tzinfo=ZoneInfo('America/Chicago')).astimezone(timezone.utc)
def sig(row):
    return tuple((k,v) for k,v in row.items() if k!='ordinal')
def mean(rows):
    amounts=[Decimal(r['quantity_inches']) for r in rows if r['kind']=='rainfall']
    return str((sum(amounts)/len(amounts)).quantize(Decimal('.001')))
unique=list({sig(r):r for r in rows}.values())
dupes=Counter(sig(r) for r in rows)
assert [n for n in dupes.values() if n>1]==[2,2]
assert all(event(r)<=issue for r in unique)
checks={}
for hour in (12,18,24):
    cutoff=datetime.fromisoformat(('2017-08-28T'+str(hour)+':00:00' if hour<24 else '2017-08-29T00:00:00')+'+00:00')
    clocks=[event(r)<=cutoff for r in unique]
    checks[cutoff.isoformat()]={'event_clock_only':sum(clocks),'summary_clock_gate':sum(clocks) if issue<=cutoff else 0,
                              'matched_receipt_gate':0}
assert [x['event_clock_only'] for x in checks.values()]==[8,9,9]
assert [x['summary_clock_gate'] for x in checks.values()]==[0,0,9]
print(json.dumps(dict(rows=len(rows),unique_display_keys=len(unique),header_issue_utc=issue.isoformat(),
                      mean_rain_inches_raw=mean(rows),mean_rain_inches_deduplicated=mean(unique),checks=checks),indent=2))
