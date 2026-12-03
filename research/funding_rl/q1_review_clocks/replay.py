"""Check explicit research cutoff conventions, not actual historical release."""
from datetime import datetime, date, time, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import csv

HERE = Path(__file__).parent
POLICY = {
    'DR-4898-TN': ('tn_gov', 'date_convention', 'America/Chicago'),
    'DR-4899-MS': ('ms_release', 'date_convention', 'America/Chicago'),
    'DR-4900-LA': ('la_notice', 'edition_metadata', 'America/New_York'),
}
UTC = timezone.utc

def timestamp(s):
    d = datetime.fromisoformat(s)
    if d.utcoffset() is None:
        raise ValueError("timezone-aware clock required")
    return d

def boundary(row):
    if row['declaration'] not in POLICY or row['role']!='initial_approval':
        raise ValueError("Not an exact frame approval key")
    key, policy, local = POLICY[row['declaration']]
    if (row['key'], row['clock_policy'])!=(key,policy):
        raise ValueError("Wrong declared version")
    tz = ZoneInfo(local)
    day = date.fromisoformat(row['display'].split()[0])
    if policy=='date_convention':
        moment = datetime.combine(day+timedelta(days=1),time(),tz)
    else:
        p = timestamp(row['published_field'])
        m = timestamp(row['modified_field'])
        if p.astimezone(tz).date()!=day or m<p:
            raise ValueError("Inconsistent site edition metadata")
        moment = m
    return moment.astimezone(UTC)

def main():
    rows=list(csv.DictReader((HERE/'ANNOUNCEMENTS.tsv').open(), delimiter='\t'))
    selected=[row for row in rows if row['clock_policy']!='not_selected']
    if sorted(row['declaration'] for row in selected)!=sorted(POLICY):
        raise ValueError("Selected records must be unique and cover the roster")
    print('declaration\tcutoff_utc\tpasses_documentary_convention\tverified_live_receipt')
    for row in selected:
        b=boundary(row)
        for dt in (-1,0,1):
            c=b+timedelta(seconds=dt)
            print(row['declaration'],c.isoformat(),int(c>=b),0,sep='\t')

if __name__=='__main__':
    main()
