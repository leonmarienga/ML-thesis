import csv, hashlib, itertools, sys
from pathlib import Path
p=Path(sys.argv[1])
assert hashlib.sha256(p.read_bytes()).hexdigest()==Path(__file__).with_name('SCORES.sha256').read_text().strip()
rows=list(csv.DictReader(p.open()))
assert len(rows)==1128
w=csv.writer(sys.stdout,lineterminator='\n')
w.writerow(['threshold_musd','review_fraction','slots','arm','hits','overlap_real','overlap_repeat'])
for threshold,frac in itertools.product((200,500),(40,20,10)):
    sets={}; true={}
    for arm in ('real','repeat','swap'):
        picked=set();hit=0
        for y in range(2019,2025):
            f=[r for r in rows if int(r['year'])==y and r['arm']==arm]
            key=lambda r:(-float(r[f'p{threshold}']),int(r['case']))
            top=sorted(f,key=key)[:(len(f)+frac-1)//frac]
            # Independent rank definition, no sorting.
            assert [r in top for r in f]==[sum(key(s)<key(r) for s in f)<len(top) for r in f]
            for r in top:
                picked.add(int(r['case'])); hit+=int(r['band0'])>=(4 if threshold==200 else 5)
        sets[arm]=picked;true[arm]=hit
    for arm,picked in sets.items():
        w.writerow([threshold,f'1/{frac}',len(picked),arm,true[arm],len(picked & sets['real']),len(picked & sets['repeat'])])
