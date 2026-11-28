"""Independently check result identity, source availability and cutoff invariants."""
from pathlib import Path
from datetime import datetime, timedelta
import csv,hashlib,re,json,sys
r=json.loads(Path(sys.argv[1]).read_text())
root=Path(sys.argv[2])
rows=list(csv.DictReader(open('roster.csv')))
assert len(r['cutoff_cases'])==39
def d(x):return datetime.fromisoformat(x.replace('Z','+00:00'))
for y,x in zip(rows,r['cutoff_cases']):
    assert all(x[k]==y[k] for k in y)
    if x.get('index_nominal'):
        assert timedelta(0)<=d(x['cutoff'])-d(x['index_nominal'])<=timedelta(hours=12)
    if x.get('nhc_sha256'):
        p=root/x['nhc_url'].split('/')[-1]
        assert hashlib.sha256(p.read_bytes()).hexdigest()==x['nhc_sha256']
    if x['status']=='documented_timing_supported':
        nominal=d(x['index_nominal']); cutoff=d(x['cutoff'])
        m=[m for m in x['iem_matches'] if m['wmo'] and m['body_sha256']==x['nhc_body_sha256']]
        assert m and any(d(k['wmo'])<=cutoff and d(k['iem_clock'])<=cutoff and nominal<=cutoff for k in m)
        assert not any(k['corrected'] for k in x['iem_matches'])
case=r['correction_stress']
assert case['status']=='correction_or_divergent_versions'
assert not case['event'] in [x['event'] for x in rows]
copies=[]
for pid in ['201908281500-KNHC-WTNT25-TCMAT5','201908281500-KNHC-WTNT25-TCMAT5-CCA']:
    p=(root/(pid+'.txt')).read_text()
    m=re.search(r'WTNT25 KNHC (\d{6}).*?MAX WIND\s+(\d+) KT',p,re.S)
    assert m
    headline=next(line for line in p.splitlines() if 'FORECAST/ADVISORY NUMBER' in line)
    copies.append((m[1],'...CORRECTED' in headline))
assert copies==[('281453',False),('281503',True)],copies
assert len({x['body_sha256'] for x in case['iem_matches']})==2
print('Matched original roster, cutoff bounds, captured-product hashes, timing-supported invariants and independent Dorian WMO/correction checks.')
