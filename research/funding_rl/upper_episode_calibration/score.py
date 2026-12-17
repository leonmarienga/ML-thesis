import csv, hashlib, math, sys
from collections import defaultdict
from pathlib import Path
from statistics import median
F=Path(sys.argv[1])
if hashlib.sha256(F.read_bytes()).hexdigest()!=Path(__file__).with_name('INPUT.sha256').read_text().strip():
    raise SystemExit('Pinned input mismatch')
rows=[]
for r in csv.DictReader(F.open()):
    yr=int(r['fyDeclared'])
    assert 2019<=yr<=2024
    if r['variant']=='nested_metadata':
        rows.append((yr,r['event_group'],r['disasterNumber'],float(r['target']),float(r['amount_usd'])))
assert len(rows)==376 and len({r[2] for r in rows})==376
assert all(r[1] and min(r[3:])>=0 for r in rows)
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['unit','scale','years','n','covered','episode_years','all_covered','tails','tails_covered','median_upper_usd','median_signed_margin_usd','min_cal_episodes','infinite'])
for unit in ('declaration','episode'):
    for scale in ('dollar','scaled'):
        results=[]
        for y in range(2020,2025):
            test=[r for r in rows if r[0]==y]
            banned={r[1] for r in test}
            scores=defaultdict(list)
            for yr,g,num,t,p in rows:
                if yr>=y or g in banned:continue
                scores[g].append((t-p)/(p+1_000_000 if scale=='scaled' else 1))
            v=sorted([max(x) for x in scores.values()] if unit=='episode' else [z for x in scores.values() for z in x])
            k=(9*(len(v)+1)+9)//10
            q=v[k-1] if k<=len(v) else math.inf
            rec=[]
            for yr,g,num,t,p in test:
                u=max(0,p+q*(p+1_000_000 if scale=='scaled' else 1))
                rec.append((yr,g,t,t<=u,u,u-p,len(scores)))
            results.extend(rec)
            def summary(line,y):
                eps=defaultdict(list)
                for yr,g,t,ok,u,a,n in line:eps[yr,g].append(ok)
                tail=[r for r in line if r[2]>=50_000_000]
                w.writerow([unit,scale,y,len(line),sum(r[3] for r in line),len(eps),sum(all(q) for q in eps.values()),len(tail),sum(r[3] for r in tail),f'{median(r[4] for r in line):.2f}',f'{median(r[5] for r in line):.2f}',min(r[6] for r in line),sum(math.isinf(r[4]) for r in line)])
            summary(rec,y)
        summary(results,'pooled')
