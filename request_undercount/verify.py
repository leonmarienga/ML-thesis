"""Recalculate exposure and rank summaries independently from emitted scenario rows."""
import itertools, csv, json, statistics, sys, collections
from pathlib import Path
d=Path(sys.argv[1])
f=list(csv.DictReader(d.joinpath('cases.csv').open()))
s=json.loads(d.joinpath('summary.json').read_text())
assert len(f)==3360 and all(float(r['unfilled_units'])>=0 for r in f)
g=collections.defaultdict(dict)
h=collections.defaultdict(list)
for r in f:
    key=tuple(r[k] for k in ('phase','family','case','regime','policy','floor','severity'))
    assert r['mechanism'] not in g[key]
    g[key][r['mechanism']]=r
    key2=tuple(r[k] for k in ('phase','family','case','regime','mechanism','severity'))
    h[key2].append(r)
    assert abs(float(r['missing_units'])-float(r['severity'])*float(r['latent_units']))<1e-6
    if r['mechanism']=='full':
        assert abs(float(r['least_served'])-float(r['reported_least_served']))<1e-8
primary=[]
for key,rows in g.items():
    if 'full' in rows:
        assert len(rows)==1
        continue
    assert set(rows.keys())=={'access','uniform'}
    a,u=(rows[k] for k in ('access','uniform'))
    assert abs(float(a['missing_units'])-float(u['missing_units']))<1e-6
    if key[-3:] == ('maxmin','0','0.25'):
        primary.append(float(a['reachable_floor'])-float(u['reachable_floor']))
assert len(primary)==48 and abs(statistics.mean(primary)-s['primary_access_minus_uniform_reachable_floor'])<1e-10
def compare(dx):
    if dx>1e-8:return 1
    if dx< -1e-8:return -1
    return 0
stat=collections.defaultdict(collections.Counter)
for key,v in h.items():
    assert len(v)==10
    a=stat[key[-2:]]
    for i,j in itertools.combinations(v,2):
        u,w=(compare(float(i[k])-float(j[k])) for k in ('reported_least_served','least_served'))
        a['reversals']+=u*w<0
        a['reported_ties']+=u==0
        a['latent_ties']+=w==0
        a['rank_pairs']+=1
for v in s['rank_summary']:
    key=v['mechanism'],format(v['severity'],'.12g')
    assert all(v[k]==n for k,n in stat[key].items()),(key,v,stat[key])
print('Verified all 3,360 severity balances, 1,440 access/uniform exact matched contrasts, primary mean, and 15,120 ranking pair counts from case CSV.')
