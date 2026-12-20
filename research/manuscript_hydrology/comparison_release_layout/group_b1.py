"""Keep the B1 figure with its caption using the local F6 style precedent."""
import hashlib,json,sys
from pathlib import Path
from docx import Document
from lxml.etree import tostring
src,out=map(Path,sys.argv[1:])
d=Document(src)
before=[tostring(x) for x in d.element.body]
i,=[i for i,p in enumerate(d.paragraphs) if p.text.startswith("Figure B1.")]
fig,cap=d.paragraphs[i-1:i+1]
assert not fig.text and len(fig._p.xpath(".//w:drawing"))==1
assert d.paragraphs[i-2].text=="Appendix B Allocation frontier"
p=d.element.body
at={p.index(x._p) for x in (fig,cap)}
fig.paragraph_format.keep_with_next=True
cap.paragraph_format.keep_with_next=False
cap.paragraph_format.keep_together=True
d.save(out)
after=Document(out)
assert len(before)==len(after.element.body)
assert {i for i,x in enumerate(after.element.body) if tostring(x)!=before[i]}==at
assert [p.text for p in after.paragraphs]==[p.text for p in d.paragraphs]
print(json.dumps({"modified_body_nodes":2,"unchanged_body_nodes":len(before)-2,
 "docx_sha256":hashlib.sha256(out.read_bytes()).hexdigest()},indent=2))
