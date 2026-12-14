"""Verify that both appendix repairs survive Word-to-PDF export."""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile
import fitz
from lxml import etree

parent, a, b = map(Path,sys.argv[1:])
assert a.with_suffix(".docx").read_bytes()==b.with_suffix(".docx").read_bytes()
xml="word/document.xml"
with ZipFile(parent.with_suffix(".docx")) as p, ZipFile(a.with_suffix(".docx")) as d:
    assert p.namelist()==d.namelist()
    assert [f for f in p.namelist() if p.read(f)!=d.read(f)]==[xml]
    roots=[etree.fromstring(z.read(xml)) for z in (p,d)]
    n={"m":roots[0].nsmap["m"],"w":roots[0].nsmap["w"]}
    counts=[len(t.xpath(".//m:oMath",namespaces=n)) for t in roots]
    assert counts==[170,173],counts
    assert [len(t.xpath(".//w:drawing",namespaces=n)) for t in roots]==[11,11]
    assert [len(t.xpath("./w:body/w:tbl",namespaces=n)) for t in roots]==[45,45]
with fitz.open(parent) as old,fitz.open(a) as cur,fitz.open(b) as two:
    assert len(old)==len(cur)==len(two)==92
    assert cur.get_toc()==two.get_toc()
    pchange=[]
    h=[]
    for n,(p,q,r) in enumerate(zip(old,cur,two,strict=True),1):
        dst=lambda u:[{k:str(v) for k,v in l.items() if k not in ("xref","id")} for l in u.get_links()]
        assert q.get_text()==r.get_text() and dst(q)==dst(r)
        render=lambda u:u.get_pixmap(dpi=132,alpha=False).samples
        px=render(q)
        assert px==render(r)
        if px!=render(p):pchange.append(n)
        h.append(sha256(px).hexdigest())
    assert 73 in pchange and 81 in pchange and all(73<=p<=84 for p in pchange),pchange
    reward=re.sub(r"\s+","",cur[72].get_text())
    assert "implementedrewardis" in reward and "¿" not in reward
    for k in ("abs","0.25","1.5","0.5","0.95","10+20","terminal"): assert k in reward,k
    obj=cur[80].get_text()
    for k in ("Declared distribution:","Worst world:","Probability ambiguity:"):
        chunk=obj.split(k,1)[1].split(".",1)[0]
        assert "max" in chunk,(k,chunk)
    assert "(probability ambiguity)" not in obj
    print(json.dumps({"modification_scope":"Formatting only; two appendix blocks. Other OOXML package parts byte-identical.",
                      "docx_sha256":sha256(a.with_suffix(".docx").read_bytes()).hexdigest(),
                      "pdf_sha256":sha256(a.read_bytes()).hexdigest(),
                      "page_count":len(cur),"math_counts":counts,"changed_pdf_pages_at_132dpi":pchange,
                      "both_renders_equal_in_text_links_outlines_and_pixels":True,
                      "pdf_pixel_manifest_sha256":sha256("".join(h).encode()).hexdigest(),
                      "legacy_reward_terms_visible":5,"allocation_objectives_visible":3},sort_keys=True,indent=2))
