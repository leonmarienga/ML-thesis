"""Verify internal navigation, preserved figures and new table in A4/Word output."""
import hashlib
import json
from pathlib import Path
import sys
import zipfile

import fitz
from lxml import etree as E

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"
R = "{http://schemas.openxmlformats.org/package/2006/relationships}"
word, pdf, manifest = map(Path,sys.argv[1:4])
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
with zipfile.ZipFile(word) as z:
    doc=E.fromstring(z.read("word/document.xml"))
    rel=E.fromstring(z.read("word/_rels/document.xml.rels"))
    tables=list(doc.iter(W+"tbl"))
    assert len(tables)==32
    assert len([n for n in z.namelist() if n.startswith("word/media/")])==11
    assert len(list(doc.iter(M+"oMath")))==132
    headings={}
    for p in doc.iter(W+"p"):
        for b in p.findall(W+"bookmarkStart"):
            if b.get(W+"name"):
                headings[b.get(W+"name")]="".join(n.text or "" for n in p.iter(W+"t"))
    targets=[h.get(W+"anchor") for h in doc.iter(W+"hyperlink") if h.get(W+"anchor")]
    assert len(targets)==31 and set(targets)<=headings.keys()
    ul=[h.get(W+"anchor") for h in doc.iter(W+"hyperlink") if "".join(x.text or "" for x in h.iter(W+"t")).startswith("Appendix U ")]
    assert len(ul)==1 and headings[ul[0]].startswith("Appendix U ")
    paths=[x.split("\t")[1] for x in manifest.read_text().splitlines()]
    used={e.get("Target") for e in rel.iter(R+"Relationship") if e.get("Target")}
    needles=["https://github.com/leonmarienga/ML-thesis/blob/390428cbd1b2e65d123e4f378a51e846a1b69e83/"+p for p in paths]
    assert set(needles)<=used
D=fitz.open(pdf)
toc=D.get_toc()
links=[l for p in D for l in p.get_links()]
assert set(needles)<={l.get("uri") for l in links}
assert all(abs(p.rect.width-595.3)<1 and abs(p.rect.height-841.9)<1 for p in D)
assert all(p.get_text().strip() for p in D)
sections=[(label,page) for _,label,page in toc if label.startswith(("3.19","4.19","5.12","Appendix U "))]
assert len(sections)==4
appendix_page=next(page for label,page in sections if label.startswith("Appendix U "))
page=D[appendix_page-1]
t=page.get_text()
for target in ("Table U1", "4.75%", "11.50%", "RQ5", "sixteen"):
    assert target in t,target
assert {x.get("uri") for x in page.get_links() if x.get("uri") in needles}==set(needles)
dests = [l.get("page",-1) for l in links if l["kind"]==fitz.LINK_GOTO]
assert len(dests)==31 and appendix_page-1 in dests and min(dests)>=0
for i,page in enumerate(D):
    for x0,y0,x1,y1,_,*rest in page.get_text("words"):
        assert 0<=x0<=x1<=page.rect.width+0.01 and 0<=y0<=y1<=page.rect.height+0.01, i+1
print(json.dumps({"pages":len(D),"tables":32,"images":11,"office_math":132,
                  "word_internal_links":len(targets),"pdf_goto_links":len(dests),
                  "new_external_targets":len(needles),"section_pages":sections,
                  "word_sha256":sha(word),"pdf_sha256":sha(pdf)},indent=2,sort_keys=True))
