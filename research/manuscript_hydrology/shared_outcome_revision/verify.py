"""Check old AST, linked findings, matching rendered figures and chapter structure."""
from pathlib import Path
import json,re,sys

base,new,oldhtml,newhtml=map(Path,sys.argv[1:])
a,b=(json.loads(p.read_text()) for p in (base,new))
assert a['meta']==b['meta']
i=0; extra=[]
for block in b['blocks']:
    if i<len(a['blocks']) and block==a['blocks'][i]:
        i+=1
    else:
        extra.append(block)
assert i==len(a['blocks'])==688 and len(extra)==7 and all(x['t']=='Para' for x in extra)
h=newhtml.read_text()
pattern=r'<img src="data:image/[^"]+"'
assert re.findall(pattern,oldhtml.read_text())==re.findall(pattern,h)
assert len(re.findall(pattern,h))+h.count('<svg ')==11
assert len(re.findall(r'id="chapter-[1-6]-[^"]+"',h))==6
flat=re.sub(r'\s+',' ',h)
for marker in ('401, 398 and 349 days','5,895 million','5,853 million','240 million','235 million','264 million',
               '−62.5 to +75','−25 to +50','4,096','personal warning lead undefined'):
    assert marker in flat,marker
for sha,slug in (
    ('c1704e5a76e1ada3334ca8123a901722456c23d3','synthetic/paired_episode_interval_bounds/PROTOCOL.md'),
    ('3da974fd3327507f732003571fa1f3f7e2ea3199','funding_rl/harvey_funding_vintages/REPORT.md'),
    ('f1d0562d9f46d53beb13058c200747efdb39df91','synthetic/paired_episode_interval_bounds/REPORT.md'),
    ('dd26744063fd37c9bb92ab66be068730081a9764','prototype/joplin_snapshot_reconciliation/REPORT.md'),
):
    assert f'href="https://github.com/leonmarienga/ML-thesis/blob/{sha}/research/{slug}"' in h
print('All 688 prior blocks retained; seven new paragraphs; six chapter headings and the same 11 figures; four exact evidence links.')
