"""Adapt the pinned Word patcher without rewriting inherited chapters."""
from pathlib import Path
import hashlib
import json
import sys

prior, first, second = map(Path, sys.argv[1:])
source=prior.read_text()
source=source.replace("Insert eight verified Markdown subsections into the exact Post-W DOCX.","Insert two logged source revisions into the fixed Tail-Flow DOCX.")
source=source.replace("53a0f6180b69be8199a41a90037087c0557c098c059f9b18b056ad922bac5262","4daf4c30771e42356799f516b2b70bc80c945c284609ba7067b113820aa46500")
source=source.replace('previous={}','previous={1:"TailFlowSection3",2:"TailFlowSection5",3:"TailFlowSection7"}')
source=source.replace("anchor=f'TailFlowSection{i}'","anchor=f'PairedSupportSection{i}'")
source=source.replace('assert len(placed)==8 and len(links)==11','assert len(placed)==6 and len(links)>=5')
marker='new_positions={i for i,c in enumerate(body) if c in inserted}'
assert source.count(marker)==1
source=source.replace(marker, """tail = json.loads(a.sections.with_name("conclusion.json").read_text())
at, = [p for p in d.paragraphs if p.style.style_id=="Heading3" and p.text==tail[0]]
added=at.insert_paragraph_before(tail[1],style="Body Text")
inserted.add(added._p)
"""+marker)
Path("stage.py").write_text(source)
old,new=[json.loads(p.read_text()) for p in (first,second)]
sec=[(group,mark,revision[mark]) for group,mark in enumerate(old,1) for revision in (old,new)]
assert len(sec)==6
Path("sections.json").write_text(json.dumps(sec,ensure_ascii=False))
k="### 6.2 Defensible use and next validation"
Path("conclusion.json").write_text(json.dumps([k[4:],new[k].strip()],ensure_ascii=False))
