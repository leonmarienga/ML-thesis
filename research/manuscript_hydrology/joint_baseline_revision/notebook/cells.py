# %% Pin exactly the six archived inputs. Paths are relative to the repository root.
import csv, gzip, io, json, re
from datetime import date, datetime
from fractions import Fraction as F
from hashlib import sha1
from itertools import combinations, product
from pathlib import Path

inputs = {
    'research/physical/caldor_archive_clocks/records.json': '0426413ae12f1a901c6032eedc2e46633a406e6d',
    'research/physical/caldor_nirops_geometry/observations.csv': '801123a5240972e2803a907a5f0eace5a376b0c0',
    'research/physical/caldor_nirops_geometry/pairs.csv': '0a12e52151a7de26a878e6012be0a7547fd4699f',
    'research/synthetic/non_nested_lot_routing/cells.jsonl.gz': 'e2c12f685c4b335e69aca291616e264cdc311f8f',
    'research/followup_20261128/rq5_carryover_design/RESULTS.json': '1ed13e89b0344dcf7ec5afe18f9605fd95b2cb2b',
    'research/manuscript_hydrology/joint_baseline_revision/results.md': '93101bb134f7b496b04de8d0af1662b8a4c68650',
}
root = Path.cwd()
while not (root / next(iter(inputs))).is_file() and root != root.parent:
    root = root.parent
staged = {}
for path, digest in inputs.items():
    b = (root / path).read_bytes()
    git_sha = sha1(f'blob {len(b)}\0'.encode() + b).hexdigest()
    if git_sha != digest:
        raise ValueError(f'archive checksum mismatch: {path}')
    staged[Path(path).name] = b
print(f'Pinned {len(staged)} files; no download or model training.')

# %% Caldor bulletin date and reported acreage
bulletins = json.loads(staged['records.json'])
rows = []
for row in bulletins['bulletins']:
    ymd = re.fullmatch(r'pict(\d{8})-\d{6}-\d+\.pdf', row['key'])[1]
    rows.append((date.fromisoformat(ymd),date.fromisoformat(row['cover']),row['size']))
assert len(rows) == 6 and {(cover-name).days for name,cover,_ in rows} == {31}
c = date(2021,8,31)
by_name = [r for r in rows if r[0] <= c]
by_cover = [r for r in rows if r[1] <= c]
difference = max(by_name,key=lambda r:r[0])[2] - max(by_cover,key=lambda r:r[1])[2]
assert (len(by_name)-len(by_cover),difference) == (4,72091)
assert bulletins['availability']['recipient'] is None
print('Six date mismatches of 31 days; four premature bulletins; 72,091 reported acres difference.')

# %% Caldor acquired geometry: verify archived pairs and recover headline metrics
def csv_rows(name):
    return list(csv.DictReader(io.StringIO(staged[name].decode())))
obs, pairs = csv_rows('observations.csv'), csv_rows('pairs.csv')
assert len(obs) == 21 and len(pairs) == 20
for p,o,n in zip(pairs,obs[:-1],obs[1:],strict=True):
    assert o['member'].endswith(p['prior']) and n['member'].endswith(p['target'])
    for col,dcol in [('filename_clock_as_pdt','minutes_all_pdt'),('filename_suffix_literal','minutes_suffix_literal')]:
        assert (datetime.fromisoformat(n[col])-datetime.fromisoformat(o[col])).total_seconds() == 60*int(p[dcol])
    a,b = F(o['area_acres']),F(n['area_acres'])
    g,l = F(p['added_acres']),F(p['removed_acres'])
    assert g > 0 and l > 0 and abs((b-a)-(g-l)) <= F(2,10**6)
    assert abs((a-l)/(a+g)-F(p['persistence_jaccard'])) < F(1,10**9)
    assert abs(abs(b-a)-F(p['persistence_abs_error_acres'])) <= F(2,10**6)
def mean_frac(seq):
    seq = list(seq)
    return sum(seq,F())/len(seq)
mae = mean_frac(F(p['persistence_abs_error_acres']) for p in pairs)
jaccard = mean_frac(F(p['persistence_jaccard']) for p in pairs)
changed = sum(p['minutes_all_pdt'] != p['minutes_suffix_literal'] for p in pairs)
admissible = [sum(int(p[col]) <= 26*60 for p in pairs) for col in ('minutes_all_pdt','minutes_suffix_literal')]
assert (round(mae,2),round(jaccard,5),changed,admissible) == (F('8312.84'),F('0.93258'),2,[14,13])
print(f'One fire, 20 transitions: Jaccard {float(jaccard):.5f}, area MAE {float(mae):,.2f} acres; 26 h: 14→13.')

# %% Fictional lot routing: verify each archived choice and aggregate held service
lot = [json.loads(line) for line in gzip.decompress(staged['cells.jsonl.gz']).splitlines()]
assert len(lot) == 96 and sum(r['n'] for r in lot) == 2292
delays = [(0,0,0),(2,0,1),(0,1,2),(2,2,3),(1,3,0)]
failed = {True:0, False:0}
hold = {n:0 for n in ('mean','slack')}
improved = 0
for r in lot:
    for plan,scores,diag in r['choices'].values():
        use = [i for i in plan if i < 4]
        assert len(set(use)) == len(use) == diag[3]
        assert all(i==4 or r['masks'][i] & (1<<z) for z,i in enumerate(plan))
        actual = [sum(i<4 and r['life'][i]>=r['route'][z]+r['margin']+d[z] for z,i in enumerate(plan)) for d in delays]
        assert actual == scores and scores[0]==len(use)
        assert diag[0] == sum(s*w for s,w in zip(scores,r['law']))
    ch = r['choices']
    failed[r['masks']==[7,7,7,7]] += all(ch[k][2][0] < ch['mean'][2][0] for k in ('near','scarcity'))
    assert ch['mean'][2][0] == ch['slack'][2][0]
    a,b = [sum(ch[k][1][3:]) for k in ('mean','slack')]
    hold['mean'] += a; hold['slack'] += b
    assert b >= a
    improved += b > a
assert failed == {True:21,False:44} and hold == {'mean':304,'slack':322} and improved == 14
print('96 fictional cells: both greedy below optimum in 21 complete and 44 non-nested cells; held receipts 304→322.')

# %% Fictional human–AI comparison: re-enumerate from the archived scoring ledger
data = json.loads(staged['RESULTS.json'])
ledger = data['ledger']
by_pos = {(r['block'],r['type'],r['position']):(F(r['u_score']),F(r['h_score'])) for r in ledger['rows']}
assert len(by_pos) == 32
types = tuple(sorted({r['type'] for r in ledger['rows']}))
assignments = tuple(product(tuple(combinations(types,2)),repeat=4))
assert len(assignments) == data['analysis']['assignments'] == 1296
direct = mean_frac(h-u for u,h in by_pos.values())
for world,mask in ledger['carry_masks'].items():
    parallel,crossover = [],[]
    for exposed in assignments:
        par,cross = F(0),F(0)
        for (block,kind,pos),(u,h) in by_pos.items():
            was_exposed = kind in exposed[block]
            par += h if was_exposed else -u
            carried = (F(0) if world=='adverse' else h) if kind in mask else u
            cross += (h if was_exposed else -u) if pos==0 else (-carried if was_exposed else h)
        parallel.append(par/16); crossover.append(cross/16)
    saved = data['analysis']['summary'][world]
    for key, scores in [('parallel',parallel),('crossover',crossover)]:
        assert [min(scores),mean_frac(scores),max(scores)] == list(map(F,saved[key]))
    assert mean_frac(parallel) == direct
print('1,296 assignments × 5 fictional worlds; direct +10.16 pp, crossover +2.28 pp under adopter carryover.')

# %% Locate verified values in manuscript table and close with scope
manuscript = staged['results.md'].decode()
for value in ('T27','72,091','0.93258','8,312.84','44 of 72','21 of 24','304 to 322','+10.16','+2.28','+15.76'):
    assert value in manuscript
print('T27 supported by four archived calculation streams. No held-out funding, field claim, or participant result.')
