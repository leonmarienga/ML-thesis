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
assert i==len(a['blocks'])==695 and len(extra)==10
assert [x['t'] for x in extra].count('Header')==2
assert [x['t'] for x in extra].count('Para')==8
h=newhtml.read_text()
pattern=r'<img src="data:image/[^"]+"'
assert re.findall(pattern,oldhtml.read_text())==re.findall(pattern,h)
assert len(re.findall(pattern,h))+h.count('<svg ')==11
assert len(re.findall(r'id="chapter-[1-6]-[^"]+"',h))==6
flat=re.sub(r'\s+',' ',h)
for marker in ('3.33 Compare like forecast windows','4.33 Forecast windows','eight of nine figure panels','20 and 11 hours','19:30 UTC','19:31','6 h 43 min','3 h 2 min','284 indexed','0.7356 m','−4 to +3 crates','0 to +1 crate'):
    assert marker in flat,marker
urls=["https://github.com/leonmarienga/ML-thesis/blob/e8a4c20980b83125309709c2f01d39938fdd2168/research/physical/helene_ero_clock/REPORT.md","https://github.com/leonmarienga/ML-thesis/blob/ab39ab8149a2e3aaa492d68cfcacf05ea95688bf/research/physical/helene_ero_text_clock/REPORT.md","https://github.com/leonmarienga/ML-thesis/blob/3ad473a46e68f685d9141e1a3306527959e73426/research/physical/tbofs_datum_grid_gate/REPORT.md","https://github.com/leonmarienga/ML-thesis/blob/bb00ea0b933338da637b97ae43387539f6b8a477/research/logistics/paired_receipt_audit/REPORT.md"]
for url in urls:
    assert f'href="{url}"' in h,url
print('695 predecessor blocks retained; two sections and eight paragraphs; six chapters; 11 identical figures; four exact evidence links.')
