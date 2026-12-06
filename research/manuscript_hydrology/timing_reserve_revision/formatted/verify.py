"""Verify Word structure, source links, PDF target placement and page geometry."""
import hashlib, json, sys
from pathlib import Path
import zipfile
import fitz
from lxml import etree as E
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M="{http://schemas.openxmlformats.org/officeDocument/2006/math}"
R="{http://schemas.openxmlformats.org/package/2006/relationships}"
word,pdf,pins=map(Path,sys.argv[1:])
base="https://github.com/leonmarienga/ML-thesis/blob/346d71728e7a40d5e72d57d1f8fa574c7d48ee8c/"
urls={base+s.split("\t")[1] for s in pins.read_text().splitlines() if s.endswith("/REPORT.md")}
assert len(urls)==5
with zipfile.ZipFile(word) as z:
    doc=E.fromstring(z.read("word/document.xml"))
    rel=E.fromstring(z.read("word/_rels/document.xml.rels"))
    tables=list(doc.iter(W+"tbl"))
    assert len(tables)==33 and len(list(doc.iter(M+"oMath")))==132
    assert sum(x.startswith("word/media/") for x in z.namelist())==11
    display=lambda n:"".join(x.text or "" for x in n.iter(W+"t"))
    anchors={b.get(W+"name"):display(p) for p in doc.iter(W+"p") for b in p.findall(W+"bookmarkStart")}
    links={display(h):h.get(W+"anchor") for h in doc.iter(W+"hyperlink") if h.get(W+"anchor")}
    assert len(links)==32 and set(links.values())<=anchors.keys()
    v=next(a for label,a in links.items() if label.startswith("Appendix V "))
    assert anchors[v].startswith("Appendix V ")
    assert len([t for t in tables if "Independent AI-only dispatch" in display(t)])==1
    assert urls<={r.get("Target") for r in rel.iter(R+"Relationship")}

d=fitz.open(pdf)
xl=[l for p in d for l in p.get_links()]
assert urls<={l.get("uri") for l in xl}
toc=[(label,n) for _,label,n in d.get_toc() if label.startswith(("3.20","4.20","5.13","Chapter 6 ","Appendix V "))]
assert len(toc)==5
vp=next(n for label,n in toc if label.startswith("Appendix V "))
p=d[vp-1]
for key in ("Table V1","73/96","H-16-95","volume falls"):
    assert key in " ".join(p.get_text().split()),key
assert urls<={l.get("uri") for l in p.get_links()}
g=[l["page"] for l in xl if l["kind"]==fitz.LINK_GOTO]
assert len(g)==32 and vp-1 in g and min(g)>=0
coverage=[]
for p in d:
    assert abs(p.rect.width-595.3)<1 and abs(p.rect.height-841.9)<1
    words=p.get_text("words")
    assert words
    for x0,y0,x1,y1,*_ in words:
        assert 0<=x0<=x1<=p.rect.width+.01 and 0<=y0<=y1<=p.rect.height+.01
    coverage.append(len(words))
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
print(json.dumps(dict(pages=len(d),tables=len(tables),images=11,office_math=132,word_internal_links=len(links),
    pdf_internal_links=len(g),new_external_targets=len(urls),section_pages=toc,
    pages_under_70_words=[[i,n] for i,n in enumerate(coverage,1) if n<70],
    word_sha256=H(word),pdf_sha256=H(pdf)),indent=2,sort_keys=True))
