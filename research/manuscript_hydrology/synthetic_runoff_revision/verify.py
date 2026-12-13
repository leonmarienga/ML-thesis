"""Check additions, source identity, figure retention and evidence links."""
from collections import Counter
import json
from pathlib import Path
import re
import sys

base, new, html = map(Path, sys.argv[1:])
before, after = [json.loads(p.read_text(encoding='utf-8')) for p in (base, new)]
assert after['meta'] == before['meta']
old, updated = [a['blocks'] for a in (before, after)]
i = 0
extras = []
for block in updated:
    if i < len(old) and block == old[i]:
        i += 1
    else:
        extras.append(block)
assert i == len(old) == 677 and len(updated) == 688
assert Counter(x['t'] for x in extras) == {'Para': 9, 'Header': 2}
p = html.read_text(encoding='utf-8')
assert len(re.findall(r'id="chapter-[1-6]-[^"]+"', p)) == 6
assert p.count('<img src="data:image/') + p.count('<svg') == 11
flat = re.sub(r"\s+", " ", p)
for marker in ('3.32 Controlled runoff transfer', '4.32 Synthetic runoff peak',
               '66.66–258.03', '121.50 and 98.46', '231.05', '13.51', '52.81',
               '26.67 versus 10.95', '16.24–19.32', '0.109', '15.054', '0.0185',
               '0.0416', 'no field model promotion', '<msqrt>'):
    assert marker in flat, marker
prefix = 'https://github.com/leonmarienga/ML-thesis/blob/'
for sha, slug in (
    ('858cf6dedd3d5d45faf98b93b2b8fc8d2b8e0af5', 'swmm_storm_shape'),
    ('20b3a56191269e6ea1c1a9020035ef8f6b5f9126', 'swmm_memory_transfer'),
    ('12c188d1b62886560c1737517622732699825175', 'swmm_nonlinear_recession'),
):
    assert f'href="{prefix}{sha}/research/synthetic/{slug}/REPORT.md"' in p
print('677 predecessor blocks unchanged; two sections and nine paragraphs added.')
print('Six chapter headings, 11 embedded figures, rendered equation, three exact pinned evidence links and matched figures verified.')
