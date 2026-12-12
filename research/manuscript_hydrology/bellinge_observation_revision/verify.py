"""Verify only the seven checkpointed paragraphs were added to the full manuscript."""
import json,re,sys
from pathlib import Path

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
assert i==len(old)==670 and len(extra)==7 and all(b['t']=='Para' for b in extra)
p=html.read_text(encoding='utf-8')
for fragment in ('3.31','4.31','5.1','6.5','17,562','16,477','0.34662','0.33492','0.35544','0.35926','+0.00129'):
    assert fragment in p,fragment
assert len(re.findall(r'id="chapter-[1-6]-[^"]+"',p))==6
assert p.count('<img src="data:image/')+p.count('<svg')==11
for link in ('bellinge_causal_source_gate/REPORT.md','bellinge_raw_overlap/REPORT.md',
             'bellinge_aarslev_gate/REPORT.md','bellinge_aarslev_pilot/REPORT.md',
             'bellinge_aarslev_pilot/PROTOCOL.md'):
    assert link+'"' in p
print('All 670 original blocks retained; seven new paragraphs; six chapters, 11 embedded figures and five exact evidence links.')
