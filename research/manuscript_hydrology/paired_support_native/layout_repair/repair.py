"""Preserve the successor's content; fix F6 pagination and link Appendix W."""
import hashlib
from copy import deepcopy
from pathlib import Path
import sys
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from lxml.etree import tostring

src,dst=map(Path, sys.argv[1:])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="5a41d8d8d382b8ec0eafa74f396f57f6ac94d2eab1d6b4b46953ab706c6868d0"
d=Document(src)
body=d.element.body
original=[tostring(x) for x in body]
caption,=[p for p in d.paragraphs if p.text.startswith("Figure F6. The matrix")]
image=next(p for p in d.paragraphs if p._p is caption._p.getprevious())
assert len(image._p.xpath(".//w:drawing"))==1
w,=[p for p in d.paragraphs if p.style.style_id=="Heading2" and p.text.startswith("Appendix W ")]
v,=[p for p in d.paragraphs if p.style.style_id=="Normal" and p.text.startswith("Appendix V ") and p._p.xpath("./w:hyperlink")]
changed={body.index(p._p) for p in (caption,image,w)}
caption.paragraph_format.keep_together=True
image.paragraph_format.keep_with_next=True
anchor="PairedSupportAppendixW"
assert not body.xpath(f'.//w:bookmarkStart[@w:name="{anchor}"]')
new_id=str(1+max(int(e.get(qn("w:id"))) for e in body.xpath(".//w:bookmarkStart")))
start,end=OxmlElement("w:bookmarkStart"),OxmlElement("w:bookmarkEnd")
start.set(qn("w:id"),new_id)
start.set(qn("w:name"),anchor)
end.set(qn("w:id"),new_id)
w._p.insert(1,start)
w._p.append(end)
nav=deepcopy(v._p)
h,=nav.xpath("./w:hyperlink")
h.set(qn("w:anchor"),anchor)
field,=h.xpath(".//w:t")
field.text=w.text
v._p.addnext(nav)
nav_index=body.index(nav)
d.save(dst)
out=Document(dst)
nodes=[x for i,x in enumerate(out.element.body) if i!=nav_index]
assert len(nodes)==len(original)
assert {i for i,(a,b) in enumerate(zip(original,nodes)) if a!=tostring(b)}==changed
base=Document(src)
assert [p.text for i,p in enumerate(out.paragraphs) if p.text!=w.text or p.style.style_id!="Normal"]==[p.text for p in base.paragraphs]
assert len(out.tables)==len(base.tables)
print(f"3 permitted body nodes changed, 1 contents row added, {len(original)-3} inherited nodes byte-identical.")
