# %% Verify exact reduced inputs
import csv
from collections import Counter, defaultdict
from datetime import datetime
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json

ROOT = Path.cwd()
E = ROOT / 'evidence'
with (ROOT / 'INPUTS.tsv').open(newline='', encoding='utf-8') as f:
    source_rows = list(csv.DictReader(f, delimiter='\t'))
assert len(source_rows) == 9
assert {r['local_name'] for r in source_rows} == {p.name for p in E.iterdir() if p.is_file()}
for row in source_rows:
    assert sha256((E / row['local_name']).read_bytes()).hexdigest() == row['sha256'], row['local_name']


def read(f, delim=','):
    with (E / f).open(newline='', encoding='utf-8') as handle:
        return list(csv.DictReader(handle, delimiter=delim))


def only(rows, **q):
    matches = [r for r in rows if all(r[k] == str(v) for k, v in q.items())]
    assert len(matches) == 1, q
    return matches[0]


print('Nine exact reduced inputs passed SHA-256 verification before parsing.')

# %% Rhodes: source edition versus image cadence
rh = json.loads((E / 'RHODES.json').read_text(encoding='utf-8'))
rho = rh['records']
minute = lambda later, earlier: int((datetime.fromisoformat(later)
                                     - datetime.fromisoformat(earlier)).total_seconds() // 60)
assert len(rho) == 9 and rh['episode_count'] == 1
gaps = [minute(b['image_time'], a['image_time']) for a,b in zip(rho,rho[1:])]
lags = [minute(b['image_time'], a['delivery']) for a,b in zip(rho,rho[1:])]
assert gaps == [r['acq_minutes'] for r in rh['pairs']]
assert lags == [r['from_delivery_minutes'] for r in rh['pairs']]
hits = sum(1380 <= minute(b['image_time'], a['delivery']) <= 1500 for a,b in product(rho,rho))
assert (sum(1380 <= a <= 1500 for a in gaps), hits, sum(a<0 for a in lags)) == (8,0,2)
print('Rhodes: 8 adjacent imaging matches, 0 exact-delivery-clock matches, 2 next images before delivery.')

# %% PAGER: modeled exposure on edition-specific support
pa = read('PAGER.tsv','\t')
assert len(pa)==15
cutoff = {'at_60min':3600000,'at_24h':86400000}
for r in pa:
    q=[int(r[f'mmi_{i}']) for i in range(1,11)]
    assert int(r['pop_vii_plus'])==sum(q[6:]) and int(r['pop_viii_plus'])==sum(q[7:])
    assert r['within_15min']=='0'
    if r['role'] in cutoff:
        assert 0 < int(r['edition_ms'])-int(r['origin_ms']) <= cutoff[r['role']]
morocco = tuple(int(only(pa,event='us7000kufc',role=role)['pop_viii_plus'])
                for role in ('marked_release','at_60min','at_24h'))
assert morocco==(2956,1,119098)
print('PAGER: 15 selection rows, 150 exposure bins; Morocco VIII+ 2956, 1, 119098. Modeled exposure only.')

# %% 1992 costs: match arithmetic without inventing a signed target
ga = read('GAO.csv')
comps = read('COMPONENTS.csv')
assert len(comps)==39
regions = ('FL','LA','HI','GU')
assert [sum(not row[k] for row in comps) for k in regions]==[0,0,0,21]
for r in comps:
    assert sum(int(r[k]) for k in regions if r[k]) == int(r['printed_total'])
for loc in regions:
    r=only(ga,location=loc)
    for agency, label in (('DOD','dod'),('USACE','usace')):
        amounts=[x[loc] for x in comps if x['agency']==agency]
        if all(amounts):
            assert sum(map(int,amounts))==int(r[label+'_kusd'])
    assert int(r['dod_kusd'])+int(r['usace_kusd'])==int(r['mixed_scope_sum_kusd'])
assert sum(int(only(ga,location=k)['mixed_scope_sum_kusd']) for k in regions)==558894
fl=only(ga,location='FL')
bands=tuple(1+sum(int(fl[k])>=a for a in (100,1000,50000,200000,500000))
            for k in ('dod_kusd','usace_kusd','mixed_scope_sum_kusd'))
assert bands==(4,5,6)
print('1992 estimate audit: 558894 thousand USD; Florida rejected substitutions map to 4, 5, 6.')

# %% Allocation: vary coupling and replay all placements
wrows=read('WORLD.csv')
worlds=defaultdict(dict)
for r in wrows:
    label=tuple(int(r[k]) for k in ('w','e','h'))
    j=int(r['state'])
    assert j not in worlds[label]
    worlds[label][j]=(int(r['min_fill_times_8']),int(r['total']))
assert len(worlds)==45 and all(set(v)==set(range(4)) for v in worlds.values())
sc=read('ALLOC.csv')
laws={}
for k in range(21):
    weights=[k,20-k,20-k,k]
    laws[k]={p:tuple(sum(weights[j]*w[j][i] for j in range(4)) for i in (0,1))
             for p,w in worlds.items()}
objective=max(laws[10].values())
fixed=min(p for p in worlds if laws[10][p]==objective)
coverage=[]
for k, scores in laws.items():
    row=only(sc,k=k,role='independent')
    assert fixed==tuple(int(row[x]) for x in ('w','e','h'))
    fill,kits=scores[fixed]
    assert (fill,kits)==(int(row['expected_min_fill_times_320']),int(row['expected_total_times_40']))
    assert scores[fixed]==max(scores.values())
    coverage.append(F(fill,320))
assert (min(coverage),max(coverage))==(F(1,2),F(3,4))
print('Allocation: rescored 945 law/placement pairs from archived recourse; fixed optimum spans 50% to 75%.')

# %% Runoff: independently score the archived exact interval endpoints
counts=defaultdict(Counter)
led=read('RUNOFF_LEDGER.csv')
assert len(led)==len({(r['world'],r['volume'],r['fast_fraction'],r['method']) for r in led})==600
for r in led:
    y=F(r['truth'])
    l,h=(F(r['lo']),F(r['hi'])) if r['lo'] else (None,None)
    assert (l is None)==(h is None) and (l is None or l<=h)
    c=l is not None and l<=y<=h
    decision=('empty' if l is None else 'high' if l>=18 else 'low' if h<18 else 'uncertain')
    wrong=(decision=='high' and y<18) or (decision=='low' and y>=18)
    assert (r['covered'],r['decision'],r['wrong'])==(str(int(c)),decision,str(int(wrong)))
    counts[r['world'],r['method']].update(total=1,covered=int(c),empty=int(l is None),
        conclusive=int(decision in ('high','low')),wrong=int(wrong))
stats=read('RUNOFF.csv')
assert len(stats)==len(counts)==20
for r in stats:
    s=counts[r['world'],r['method']]
    assert all(s[k]==int(r[k]) for k in ('total','covered','empty','conclusive','wrong'))
assert [counts[w,'difference_only']['covered'] for w in ('beyond','changing','shifted_rates')]==[30,24,18]
assert counts['shifted_rates','independent_wide']['covered']==24
print('Runoff: rescored 600 intervals; common beyond bound/changing/rate shift 30/30, 24/30, 18/30.')

# %% Advice study: probabilities from the stated fictional design
rq=read('RQ5.csv')
assert len(rq)==38
for r in rq:
    n,m=int(r['pairs']),int(r['scenarios'])
    amp=9 if r['world']=='heterogeneous' else 0
    # Include the complete discretized distribution of the two shocks.
    law=Counter()
    for h,j in product(range(m+1),range(n+1)):
        value=F(3)+F(amp*(h*2-m),m)+F(4*(j*2-n),n)
        law[value]+=comb(m,h)*comb(n,j)
    denom=2**(m+n)
    actual=F(sum(w for v,w in law.items() if v<=0),denom)
    assert actual==F(r['p_nonpositive']) and F(r['variance'])==F(amp*amp,m)+F(16,n)
    radius=F(r['radius95'])
    assert 20*sum(w for v,w in law.items() if abs(v-3)<radius)<19*denom
    assert F(sum(w for v,w in law.items() if abs(v-3)<=radius),denom)==F(r['p_within_radius'])>=F(19,20)
z=F(only(rq,pairs=64,scenarios=64,world='heterogeneous')['p_nonpositive'])
assert f'{100*float(z):.2f}%'=='0.76%'
print('Advice study: 38 design cells checked; one scenario stays at 50%, 64 independent scenarios at 64 pairs gives 0.76%.')
