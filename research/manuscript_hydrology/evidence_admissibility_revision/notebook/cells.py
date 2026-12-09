# %% Verify exactly the six archived input blobs
import csv, io, json, re
from bisect import bisect_right
from datetime import date, datetime
from fractions import Fraction as F
from hashlib import sha1
from itertools import combinations, product
from pathlib import Path

inputs = {
    'research/physical/dadia_archive_clocks/audit.json': '7f2e9eebca215be1f08564cd082bd10b3daddf14',
    'research/synthetic/fire_observation_selection/cells.csv': '2189def6bbe49d69fb38c59cb5cff105d03f0e2f',
    'research/synthetic/fire_observation_selection/scores.csv': '3742051e65c3aac425b40daa230a3c66e328ca9e',
    'research/funding_rl/irma_contract_scope/records.json': '3b8963ece24abc38e601d3dc49fd914271f9658f',
    'research/funding_rl/irma_contract_scope/OUTPUT.json': 'f75502932319525dc31cbc50fee7f9b7a9e15411',
    'research/manuscript_hydrology/evidence_admissibility_revision/results.md': '72b7c96cb4efddf54442b86e08a33c23e9f977c2',
}
root = Path.cwd()
while not (root / next(iter(inputs))).is_file() and root.parent != root:
    root = root.parent
stage = {}
for path,given in inputs.items():
    body = (root/path).read_bytes()
    if sha1(f'blob {len(body)}\0'.encode()+body).hexdigest() != given:
        raise ValueError(f'archive checksum mismatch: {path}')
    key = Path(path).name
    assert key not in stage
    stage[key] = body
print(f'Pinned {len(stage)} archived inputs; no raw-publisher reads, training or FY2025 outcomes.')

# %% Dadia imagery gaps and exact edition link
dadia = json.loads(stage['audit.json'])
delin = sorted((x for x in dadia if '_DEL_' in x['vector']), key=lambda x: x['image_utc'])
assert len(dadia) == 4 and len(delin) == 3
times = [datetime.strptime(x['image_utc'],'%d/%m/%Y at %H:%M UTC') for x in delin]
assert [x['map_area_ha'] for x in delin] == [1178.2,1959.9,3859.2]
assert all(abs(x['map_area_ha']-x['vector_attribute_area_ha']) <= .05 for x in delin)
joined = [x['source_post_match'] is not None for x in delin]
assert joined == [True,False,True]
assert delin[1]['event_source_id'] == delin[2]['event_source_id'] == '5'
assert '_v2.pdf' in delin[1]['pdf'] and '_VECTORS_v1_' in delin[1]['vector']
assert all(x['source_pre_2']['src_date'] == '12/07/2021' for x in delin)
elapsed = {(i,j):int((times[j]-times[i]).total_seconds()/60) for i,j in combinations(range(3),2)}
assert elapsed == {(0,1):1405,(0,2):4270,(1,2):2865}
matches = {(i,j,h) for (i,j),m in elapsed.items() for h in (24,48) if abs(m-60*h)<=60}
eligible = {(i,j,h) for i,j,h in matches if joined[i] and joined[j]}
assert matches == {(0,1,24),(1,2,48)} and not eligible
print('Dadia: 1,178.2 / 1,959.9 / 3,859.2 ha match; source ID 5 missing in first monitoring.')
print('Two image-calendar matches, zero source-linked 24/48h matches; linked endpoints 71 h 10 min.')

# %% Recreate all fictional wildfire area errors
def csv_rows(name):
    return list(csv.DictReader(io.StringIO(stage[name].decode())))
def before_after(r,v,a,b,h):
    y = r+v*(a+(b if h==2 else 0))
    for k in range(3):
        x=r+v*h*F(k,2)
        yield abs(x-y)*(x+y)
raw = csv_rows('cells.csv')
keys = ('radius','previous_rate','regime1','regime2')
want = set(product((8,16),(2,4),range(3),range(3)))
seen = set()
cases=[]
for row in raw:
    r,v,a,b = key = tuple(int(row[k]) for k in keys)
    assert key not in seen
    seen.add(key)
    assert int(row['mass']) == (8,3,1)[a]
    losses = {h:tuple(before_after(r,v,a,b,h)) for h in (1,2)}
    assert all(losses[h] == tuple(F(row[k+str(24*h)]) for k in ('persist','damped','radial')) for h in (1,2))
    cases.append((a, F(row['mass']), losses))
assert seen == want and len(cases) == 36
print('Regenerated each case and all 216 fictional horizon-by-rule errors.')

# %% Regenerate exact fixed and selected scores
q=(F(1,4),F(1,2),F(1))
plans = [
    ('population24', (1,1,1), (1,1,1)), ('independent24', (F(1,2),)*3, (1,1,1)),
    ('informative24', q, (1,1,1)), ('no_halt24', (0,*q[1:]), (1,1,1)),
    ('next_observation',(1,1,1),(2,1,1)), ('halt24',(1,0,0),(1,1,1)),
    ('halt48',(1,0,0),(2,2,2)), ('population48',(1,1,1),(2,2,2)),
    ('ipw24',tuple(p*(1/p) for p in q),(1,1,1)),
]
scores={r['estimand']:r for r in csv_rows('scores.csv')}
assert len(scores)==len(plans)==9
for name,weights,hs in plans:
    w = [mass*weights[a] for a,mass,_ in cases]
    means=tuple(sum(weight*e[hs[a]][j] for weight,(a,_,e) in zip(w,cases,strict=True))/sum(w) for j in range(3))
    target = scores[name]
    assert sum(w) == F(target['mass'])
    assert means == tuple(F(target[k+'_mae']) for k in ('persist','damped','radial'))
    target['replay'] = means
best=lambda n:min(range(3),key=scores[n]['replay'].__getitem__)
assert [best(n) for n in ('population24','informative24','next_observation')] == [0,2,1]
assert scores['ipw24']['replay'] == scores['population24']['replay']
print('Nine exact scores matched. Best: persistence / full prior rate / half prior rate.')

# %% Irma scope and calendar arithmetic
irma=json.loads(stage['records.json'])
out=json.loads(stage['OUTPUT.json'])
limits=(100_000,1_000_000,50_000_000,200_000_000,500_000_000)
counter=[[x['id'],x['usd_approx'],1+bisect_right(limits,x['usd_approx'])] for x in irma['reported_contract_obligations']]
assert counter==out['counterfactual_contract_bands_if_mistyped'] and len({r[2] for r in counter})==4
refs=[x['ref'] for x in irma['decl_links']]
assert refs==out['declaration_candidates_not_funding_joins'] and len(set(refs))==5
assert irma['signed_net_declaration_obligations']==[] and irma['recipient_time'] is None
pub=date.fromisoformat(irma['jacksonville_article_date'])
earliest=min(date.fromisoformat(x['as_of']) for x in irma['jacksonville_counts'])
assert (pub-earliest).days==out['first_asof_to_article_calendar_days']==12
assert (date.fromisoformat(irma['gao_report_date'])-date.fromisoformat(irma['data_cutoff'])).days==out['report_cutoff_to_publication_calendar_days']==59
print('Five procurement amounts, four invalid bands, five declaration candidates, zero signed labels; 12 calendar days.')

# %% Compare with the manuscript table; preserve the evidence boundaries
edition=stage['results.md'].decode()
for token in ('T28','1,178.2','1,959.9','3,859.2','71 h 10 min','35.83','63.17','59.11','68.22','63.89',
              '12 days','No fixed-horizon forecast was scored','not independent fires','No new signed targets'):
    assert token in edition, token
for commit in ('46155adcecc685b0e56b5c8c96b0bc1ce182df69','a6d1f011ece18d73a49de931227dc22a6b2a1b55','bbb9cf0aa4227a3021900a678b1e0569c69ae358'):
    assert re.search(r'/blob/'+commit+r'/research/',edition)
print('T28 claims match the three distinct inputs. No forecast validation, model promotion or field benefit is asserted.')
