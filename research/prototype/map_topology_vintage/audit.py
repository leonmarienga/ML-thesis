"""Independently compare CSV outcomes against a table of expected snapshot route choices."""
from collections import Counter
import csv
import json
from pathlib import Path

p = Path(__file__).resolve().parent
expected = {0:('P','P','Q','X'), 30:('P','P','P','Q')}
choices = {'P':(0,10), 'Q':(1,6), 'X':(2,4)}
with (p/'ledger.csv').open() as f:
    rows = list(csv.DictReader(f))
assert len(rows) == 64
assert len({(r['lag'],r['cutoff'],r['mask']) for r in rows}) == 64
counts = {l:Counter() for l in expected}
for r in rows:
    lag, cut = int(r['lag']), int(r['cutoff'])
    k = expected[lag][cut//30]
    char, minute = choices[k]
    mask = r['mask']
    assert len(mask)==3 and not set(mask)-{'0','1'}
    a,b = int(mask[char]), int(mask[2])
    first_open = mask.rfind('1')
    assert r['oracle'] == ('' if first_open<0 else 'PQX'[first_open])
    assert int(r['oracle_min']) == (0 if first_open<0 else (10,6,4)[first_open])
    assert (r['cached'],int(r['cached_min']),r['future'],int(r['future_min'])) == (k,minute,'X',4)
    assert (int(r['cached_arrives']),int(r['future_arrives']),int(r['future_unseen'])) == (a,b,int(k!='X'))
    c = counts[lag]
    c.update(dict(cases=1,unseen=int(k!='X'),arrivals_cached=a,arrivals_future=b,
                  cached_only=int((a,b)==(1,0)),future_only=int((a,b)==(0,1)),
                  paired_arrivals=a*b))
    if a*b:
        c[f'difference:{4-minute}']+=1
saved = json.loads((p/'summary.json').read_text())
for lag,c in counts.items():
    s = saved[str(lag)]
    vals = {k:v for k,v in s.items() if k!='paired_time_differences'}
    assert all(c[k]==v for k,v in vals.items())
    assert {k.split(':')[1]:v for k,v in c.items() if k.startswith('difference:')} == s['paired_time_differences']
print('All 64 masks/cutoffs/lag cases, times, and summary counts agree.')
