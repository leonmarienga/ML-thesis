"""Check all original Pandoc AST blocks survive in order and only named prose is added."""
import json
from pathlib import Path
import sys

base,new,html=map(Path,sys.argv[1:])
old=json.loads(base.read_text())['blocks']
revised=json.loads(new.read_text())['blocks']
i=0
extra=[]
for block in revised:
    if i<len(old) and block==old[i]:
        i+=1
    else:
        extra.append(block)
assert i==len(old)==665 and len(extra)==5 and all(b['t']=='Para' for b in extra)
p=html.read_text(encoding='utf-8')
for fragment in ('4.31','5.12','6.5','8,615,244','353,266','45 and loses it in 13'):
    assert fragment in p,fragment
for i in range(1,7):
    assert 'id="chapter-'+str(i)+'-' in p
assert p.count('<img src="data:image/')+p.count('<svg')==11
for link in ('maria_usfs_initial_actions/REPORT.md','maui_usfs_action_versions/REPORT.md','route_report_recourse/REPORT.md'):
    assert link+'"' in p
print('All 665 original blocks retained; five new paragraphs; six chapters, 11 embedded figures and three exact evidence links.')
