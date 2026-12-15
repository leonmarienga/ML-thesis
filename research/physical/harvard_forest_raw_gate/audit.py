from collections import Counter
import csv,hashlib,json
from datetime import datetime,timedelta,timezone
from decimal import Decimal
from pathlib import Path
import sys

raw=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
files={'prec':('hf001-10-15min-m.csv','52801d84b5bb6b17a4dd83fa52668aa7ba664af0018e1327155734b6013bf140'),
       'au.dis':('hf070-04-15min.csv','7af46d73e8d9b6375ee7cdd05197bcd94f2e6455b1bad2bf4018166564879c8a')}
begin=datetime(2018,6,1)
keys=[(begin+timedelta(minutes=15*i)).isoformat(timespec='minutes') for i in range(1,673)]
claimed=set(keys)
out={}
admits={}
for field,(file,sha) in files.items():
    p=raw/file
    with p.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==sha
    flags=Counter()
    seen=[]
    admissible={}
    with p.open(newline='') as f:
        r=csv.reader(f)
        header=next(r)
        fidx=header.index(field)
        flagidx=header.index('f.'+field)
        for row in r:
            key=row[0]
            if key>keys[-1]:
                break
            if key not in claimed:
                continue
            seen.append(key)
            flag=row[flagidx]
            value=row[fidx]
            flags[flag or '<blank>']+=1
            if not flag and value not in ('','NA'):
                d=Decimal(value)
                if d.is_finite() and d>=0:
                    admissible[key]=d
    assert seen==keys
    admits[field]=admissible
    out[field]={'bytes':p.stat().st_size,'sha256':sha,'matched_keys':len(seen),
                'flags':dict(sorted(flags.items())),'admissible':len(admissible)}
rain=admits['prec']
est=timezone(timedelta(hours=-5))
out['exact_key_pairs']=len(keys)
out['paired_unflagged']=len(set(rain)&set(admits['au.dis']))
out['rain_wet_quarters']=sum(v>0 for v in rain.values())
out['rain_full_window_total_mm']=str(sum(rain.values())) if len(rain)==len(keys) else None
out['first_end_utc']=datetime.fromisoformat(keys[0]).replace(tzinfo=est).astimezone(timezone.utc).isoformat()
out['last_end_utc']=datetime.fromisoformat(keys[-1]).replace(tzinfo=est).astimezone(timezone.utc).isoformat()
print(json.dumps(out,indent=2))
