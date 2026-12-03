"""Verify source structure and selected table claims independently of the generator."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import json
import re
import sys

prior, current = (Path(p) for p in sys.argv[1:])
def ast(p):
    return json.loads(check_output(['pandoc','-f','markdown','-t','json',str(p)]))
def flat(j,t):
    found=[]
    def walk(x):
        if isinstance(x,dict):
            if x.get('t')==t:
                found.append(x['c'])
            for y in x.values(): walk(y)
        elif isinstance(x,list):
            for y in x: walk(y)
    walk(j)
    return found
a,b=ast(prior),ast(current)
# All pre-existing blocks survive and remain ordered, modulo parser metadata
# that tracks heading IDs. New sections must not mutate old text.
j=0
for block in b['blocks']:
    if j<len(a['blocks']) and block==a['blocks'][j]:
        j+=1
assert j==len(a['blocks']), (j,len(a['blocks']))
old_ids={r[1][0] for r in flat(a,'Header')}
ids=[r[1][0] for r in flat(b,'Header')]
assert len(set(ids))==len(ids)
assert len(ids)-len(old_ids)==5
assert Counter(re.findall('^## Chapter [1-6] ', current.read_text(), re.M))==Counter(f'## Chapter {i} ' for i in range(1,7))
assert len(flat(b,'Table'))==len(flat(a,'Table'))+1
for key in ('Image','Math'):
    assert flat(a,key)==flat(b,key)
old_links=Counter(x[-1][0] for x in flat(a,'Link'))
all_links=Counter(x[-1][0] for x in flat(b,'Link'))
pins=json.loads(Path(__file__).with_name('evidence.json').read_text())
expected=Counter(f"https://github.com/leonmarienga/ML-thesis/blob/{pins['commit']}/{row['path']}" for row in pins['files'])
assert all_links==old_links+expected
assert all(link[1:] in ids for link in all_links if link.startswith('#'))
s=current.read_text()
for a_line in (
    '| Forward funding frame | 196 source area rows → 3 declarations → 1 storm |',
    '| Coastal observation compatibility | 42 / 131 mm',
    '| Coastal model edition | +9 min (Maule); Tōhoku exact Honolulu shift unknown |',
    '| Staged review at quota two | +0.050 if independent; -0.125 if nested |',
    '| Recall with unverified nonalerts | 60.00% lower bound after 32 random audits',
    '| Reserve aid to verify one zone | 45.00% vs 55.00%; 10 vs 12 met units |',
):
    assert s.count(a_line)==1, a_line
# Published baseline is immutable; HTML is a structural preview only.
preview=check_output(['pandoc','-f','markdown','-t','html5','--standalone','--mathml','--metadata','pagetitle=Follow-up synthesis',str(current)], text=True)
targets=set(re.findall(r'\bid="([^"]+)"', preview))
assert all(link[1:] in targets for link in all_links if link.startswith('#'))
print(json.dumps(dict(six_chapters=True, prior_blocks_preserved=j, images=len(flat(b,'Image')), math_nodes=len(flat(b,'Math')), tables=len(flat(b,'Table')), header_additions=len(ids)-len(old_ids), new_exact_evidence_links=sum(expected.values()), internal_link_instances=sum(n for l,n in all_links.items() if l.startswith('#')), checked_table_rows=6, revised_sha256=sha256(current.read_bytes()).hexdigest()),sort_keys=True))
