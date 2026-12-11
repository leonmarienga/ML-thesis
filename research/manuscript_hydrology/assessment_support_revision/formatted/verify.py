"""Verify T30/T31 Word structures, two PDF builds, and page-local report links."""
from collections import Counter
from hashlib import sha256
import json,re,sys
from pathlib import Path
from zipfile import ZipFile
import fitz
from lxml import etree as E

W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M='{http://schemas.openxmlformats.org/officeDocument/2006/math}'
P='{http://schemas.openxmlformats.org/package/2006/relationships}'
name='Thesis_Evidence_Support_and_Oversight'
sha=lambda b:sha256(b).hexdigest()
def norm(s): return " ".join(s.split()).translate(str.maketrans({"“":'"',"”":'"',"‘":"'","’":"'"}))
def text(n): return "".join(x.text or "" for x in n.iter(W+"t"))
def doc(p):
    with ZipFile(p) as z:
        d=E.fromstring(z.read("word/document.xml"))
        rel=E.fromstring(z.read("word/_rels/document.xml.rels"))
        external={x.get("Target") for x in rel.iter(P+"Relationship") if x.get("TargetMode")=="External"}
        media=Counter(sha(z.read(n)) for n in z.namelist() if n.startswith("word/media/"))
    return d,external,media
def keep_in_order(prior,later):
    it=iter(later)
    for item in prior:
        assert any(item==x for x in it),str(item)[:200]
def rows(tab):
    return [[norm(text(c)) for c in row.findall(W+"tc")] for row in tab.findall(W+"tr")]
def md_table(path):
    content=path.read_text()
    parts=[s.strip("|").split("|") for s in content.splitlines() if s.startswith("|")]
    table=[[norm(re.sub(r"\[([^]]+)\]\(https://[^)]+\)",r"\1",c)) for c in row] for row in parts
           if not all(re.fullmatch(r"\s*[:\-]+\s*",c) for c in row)]
    return table,set(re.findall(r"\]\((https://[^)]+)\)",content))
def internal(doc):
    return Counter(x.get(W+"anchor") for x in doc.iter(W+"hyperlink") if x.get(W+"anchor"))

old,t30,t31,first,second=map(Path,sys.argv[1:])
a,al,am=doc(old)
current,bl,bm=doc(first/(name+".docx"))
assert am==bm and sum(bm.values())==11
version=re.compile(r"(?:Evidence units and validation revision, 10 December 2026|Evidence support and oversight revision, 11 December 2026) \(supervisor-review proof; not formal submission\)")
paragraphs=lambda d:[version.sub("[edition]",text(x)) for x in d.iter(W+"p")]
pa,pb=paragraphs(a),paragraphs(current)
keep_in_order(pa,pb)
native=lambda d:[E.tostring(x,method="c14n",exclusive=True) for x in d.iter(M+"oMath")]
nx,ny=native(a),native(current)
assert (len(nx),len(ny))==(147,152)
keep_in_order(nx,ny)
ta,tb=([rows(x) for x in d.iter(W+"tbl")] for d in (a,current))
assert (len(ta),len(tb))==(40,42)
keep_in_order(ta,tb)
t30rows,l30=md_table(t30)
t31rows,l31=md_table(t31)
assert len(t30rows)==5 and len(t31rows)==6
assert tb.count(t30rows)==tb.count(t31rows)==1
assert (len(l30),len(l31))==(4,5) and not l30 & l31
assert bl-al==l30|l31 and not al-bl
assert internal(a)==internal(current) and sum(internal(current).values())==32
captions=("T30. Mission-report timing, feature visibility and incomplete outcome verification",
          "T31. Evidence-support and missingness checks for physical comparison, service and oversight")
for c in captions:
    assert pb.count(c)==1 and pb.count(c+".")==1,(c,pb.count(c))
anchors={
    "method30":"3.28 Day-1, day-7 and day-30 administrative updates",
    "method31":"3.29 Match the support of evidence, service and comparison",
    "table30":"Ian operations briefings, one 2022 storm",
    "table31":"Ellicott City, two storms and three",
    "discussion30":"5.21 Distinguish absent features from unresolved outcomes",
    "discussion31":"5.22 Preserve the unit of assessment when results leave the model",
    "conclusion31":"6.3 Baselines and evidence requirements for the next evaluation",
}
found={k:[] for k in anchors}
report_pages={z:set() for z in l30|l31}
docpath=lambda d,ext:d/(name+"."+ext)
p,q=(fitz.open(docpath(d,"pdf")) for d in (first,second))
assert len(p)==len(q) and p.get_toc(simple=False)==q.get_toc(simple=False)
gotos=[]
for i,(x,y) in enumerate(zip(p,q),1):
    assert abs(x.rect.width-595.304)<0.06 and abs(x.rect.height-841.89)<0.06
    assert x.get_text(sort=True)==y.get_text(sort=True) and x.get_links()==y.get_links()
    assert x.get_pixmap(alpha=False).samples==y.get_pixmap(alpha=False).samples,i
    t=norm(x.get_text())
    assert len(t)>150
    for x0,y0,x1,y1,*_ in x.get_text("blocks"):
        assert 0<=x0<x1<=x.rect.width+.2 and 0<=y0<y1<=x.rect.height+.2,i
    for k,v in anchors.items():
        if v in t:found[k].append(i)
    for link in x.get_links():
        if link.get("uri") in report_pages:report_pages[link["uri"]].add(i)
        if link.get("kind")==fitz.LINK_GOTO:gotos.append(link.get("page"))
assert len(gotos)==32 and all(type(j) is int and 0<=j<len(p) for j in gotos)
assert sum(bool(re.match(r"Chapter [1-6]\b",title)) for _,title,_ in p.get_toc())==6
assert all(len(v)==1 for v in found.values()),found
assert all(report_pages[z]==set(found["table30"]) for z in l30),report_pages
assert all(report_pages[z]==set(found["table31"]) for z in l31),report_pages
for marker in ("91.01%","143 reserved FY2025"):
    assert any(marker in norm(x.get_text()) for x in p),marker
with ZipFile(docpath(first,"docx")) as x, ZipFile(docpath(second,"docx")) as y:
    assert set(x.namelist())==set(y.namelist())
    delta={n for n in x.namelist() if x.read(n)!=y.read(n)}
    assert delta<={"docProps/core.xml"},delta
    def stable(blob):
        root=E.fromstring(blob)
        for node in list(root):
            if node.tag.endswith(("}created","}modified")):root.remove(node)
        return E.tostring(root)
    assert stable(x.read("docProps/core.xml"))==stable(y.read("docProps/core.xml"))
print(json.dumps({"pages":len(p),"editable_tables":len(tb),"native_math":len(ny),
    "inherited_paragraphs":len(pa),"images":sum(bm.values()),"internal_links":len(gotos),
    "sections":found,"sources":{k:sorted(v) for k,v in report_pages.items()},
    "proof_sha256":{e:sha(docpath(first,e).read_bytes()) for e in ("docx","pdf")}},sort_keys=True,indent=2))
