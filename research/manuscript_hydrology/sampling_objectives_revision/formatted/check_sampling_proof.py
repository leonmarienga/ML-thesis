"""Compare native document content with its parent and locate new claims in PDF."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
from sys import argv
from zipfile import ZipFile
import fitz
from lxml import etree as E

word,pdf,inserts,prior_word,prior_pdf,out=map(Path,argv[1:])
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R="{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
P="{http://schemas.openxmlformats.org/package/2006/relationships}"
link=re.compile(r"\[([^]]+)\]\((https://github\.com/[^)]+)\)")
norm=lambda s:" ".join(s.split()).translate(str.maketrans({"’":"'","‘":"'"}))
plain=lambda e:"".join(n.text or "" for n in e.iter(W+"t"))
parts=[(p,link.findall(p)) for st in inserts.read_text().split("@@ ")[1:]
       for p in st.strip().split("\n",1)[1].split("\n\n")]
wanted=[norm(link.sub(r"\1",p)) for p,_ in parts]
assert len(wanted)==len(set(wanted))==9

def parse(fn):
    with ZipFile(fn) as z:
        root=E.fromstring(z.read("word/document.xml"))
        rel=E.fromstring(z.read("word/_rels/document.xml.rels"))
        hashes=Counter(sha256(z.read(n)).hexdigest() for n in z.namelist() if n.startswith("word/media/"))
    return root,{x.get("Id"):x.get("Target") for x in rel.iter(P+"Relationship")},hashes

root,ids,hashes=parse(word)
old,_,old_hashes=parse(prior_word)
assert hashes==old_hashes and sum(hashes.values())==11
current=""; rq=None; seen=[]; locations=[]
def word_signature(r, added):
    tuples=[]
    for p in r.iter(W+"p"):
        actual=norm(plain(p))
        if actual in added:
            continue
        for label in ("Warning clock and gauge evidence revision, 6 December 2026",
                      "Gauge sampling and allocation objectives revision, 7 December 2026"):
            actual=actual.replace(label,"[edition label]")
        tuples.append(actual)
    return tuples
a,b=word_signature(root,wanted),word_signature(old,[])
assert a==b,[(i,x,y) for i,(x,y) in enumerate(zip(a,b)) if x!=y][:6]
expected_gates=["3.17","3.20","4.10","4.20","4.20","4.20","5.13","6.1","6.1"]
for p in root.iter(W+"p"):
    actual=norm(plain(p))
    style=p.find(W+"pPr/"+W+"pStyle")
    if style is not None and style.get(W+"val") in {"Heading2","Heading3"}:
        current=actual
    if re.match(r"^RQ[1-5]:",actual):
        rq=actual[:3]
    if actual in wanted:
        i=len(locations)
        assert actual==wanted[i] and current.startswith(expected_gates[i]),(i,current,actual)
        if i in (7,8):
            assert rq=={7:"RQ2",8:"RQ4"}[i]
        got=[(plain(h),ids[h.get(R+"id")]) for h in p.iter(W+"hyperlink")]
        assert got==parts[i][1]
        seen.extend(got)
        locations.append(current)
assert len(locations)==9 and len(dict(seen))==5

d=fitz.open(pdf); old_d=fitz.open(prior_pdf)
pages=[norm(p.get_text()) for p in d]
dest={}
for p in d:
    for l in p.get_links():
        if l.get("uri") in {u for _,u in seen}:
            assert p.rect.contains(l["from"])
            dest.setdefault(l["uri"],set()).add(p.number+1)
assert set(dest)=={u for _,u in seen}
checks=["all 125 deterministic mappings","January–March 2022","4,125 checked scores",
        "5.38 to 5.39 ft","12:45–13:00 UTC","40.79 ft NAVD88","distinct reasons to abstain","analytic bracketing at native cadence",
        "improved its lower bound"]
markers={}
for phrase in checks:
    got=[i+1 for i,p in enumerate(pages) if phrase in p]
    assert len(got)==1,(phrase,got)
    markers[phrase]=got[0]
assert list(markers.values())==sorted(markers.values())
for s in ["02:15–02:30 UTC","36.99 ft","23/120","91.01%","143 reserved FY2025"]:
    assert any(s in p for p in pages),s
toc=[(s,n) for _,s,n in d.get_toc() if s.startswith(("3.18 ","Chapter 4 ","4.11 ","Chapter 5 ","Chapter 6 ","6.1 ","References","Appendix V "))]
assert len(toc)==8,toc

def strip_footer(p):
    return sha256(p.get_pixmap(matrix=fitz.Matrix(1,1),
           clip=fitz.Rect(25,18,p.rect.width-25,p.rect.height-45),alpha=False).samples).digest()
prior_body={strip_footer(p) for p in old_d}
same=[p.number+1 for p in d if strip_footer(p) in prior_body]
out.mkdir(parents=True,exist_ok=True)
print(json.dumps(dict(exact_new_word_paragraphs=len(locations),original_word_paragraphs_unchanged=len(b),
   word_section_labels=locations,conclusion_research_question_placement=["RQ2","RQ4"],pdf_text_pages=markers,pdf_section_pages=toc,
   internal_body_raster_match_pages=same,byte_identical_word_images=sum(hashes.values()),
   new_external_links={n:sorted(dest[u]) for n,u in seen},rendered_pdf_pages=len(d)),indent=2,sort_keys=True))
