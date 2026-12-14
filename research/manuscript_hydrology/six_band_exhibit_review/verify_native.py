"""Independently compare inherited document XML and two clean PDF renders."""
import hashlib
import json
import re
import sys
from pathlib import Path
from zipfile import ZipFile

import fitz
from lxml import etree

old, first, second = map(Path, sys.argv[1:])
h = lambda x: hashlib.sha256(x).hexdigest()
wp = "word/document.xml"
rp = "word/_rels/document.xml.rels"
w = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
m = "http://schemas.openxmlformats.org/officeDocument/2006/math"
ns = {"w": w, "m": m}
assert h(first.with_suffix(".docx").read_bytes()) == h(second.with_suffix(".docx").read_bytes())
with ZipFile(old) as a, ZipFile(first.with_suffix(".docx")) as b:
    assert set(a.namelist()) == set(b.namelist())
    changed = sorted(p for p in a.namelist() if a.read(p) != b.read(p))
    assert changed == sorted([wp, rp]), changed
    arcs_a, arcs_b = [dict((r.get("Id"), tuple(sorted(r.attrib.items()))) for r in etree.fromstring(z.read(rp))) for z in (a,b)]
    assert all(arcs_b[k] == v for k,v in arcs_a.items())
    trees = [etree.fromstring(z.read(wp)) for z in (a,b)]
    prior, current = [t.xpath("./w:body/*", namespaces=ns) for t in trees]
    stripped = lambda n: etree.tostring(n,method="c14n",exclusive=True)
    for i in (1,2):
        assert prior[i].tag == current[i].tag
        edits = [x for x,y in zip(prior[i].iter(),current[i].iter(),strict=True) if x.text!=y.text]
        assert len(edits) == 1 and edits[0].tag == "{"+w+"}t"
    # Invert the two presentation flags before comparing inherited XML.
    for i,n in enumerate(current):
        if "".join(n.xpath(".//w:t/text()",namespaces=ns)).startswith("Figure F8."):
            assert current[i-1].xpath(".//w:drawing",namespaces=ns)
            flag=current[i-1].find(f"{{{w}}}pPr/{{{w}}}keepNext")
            assert flag is not None
            flag.getparent().remove(flag)
            assert n.find(f"{{{w}}}pPr/{{{w}}}keepNext") is None
            flag.set(f"{{{w}}}val","0")
            n.find(f"{{{w}}}pPr").append(flag)
            break
    else: raise AssertionError("Missing F8 caption")
    target = iter(current[3:])
    for n in prior[3:]:
        assert any(stripped(x) == stripped(n) for x in target)
    count = lambda expr: [len(t.xpath(expr,namespaces=ns)) for t in trees]
    tables = count("./w:body/w:tbl")
    figures = count(".//w:drawing")
    math = count(".//m:oMath")
    assert tables == [44,45] and figures == [11,11] and math == [162,170]
    chapter = lambda t: ["".join(n.xpath(".//w:t/text()",namespaces=ns)) for n in t.xpath("./w:body/w:p[w:pPr/w:pStyle/@w:val='Heading2']",namespaces=ns)]
    assert [x for x in chapter(trees[0]) if re.match(r"Chapter [1-6] ",x)] == [x for x in chapter(trees[1]) if re.match(r"Chapter [1-6] ",x)]
    assert len([x for x in chapter(trees[1]) if re.match(r"Chapter [1-6] ",x)]) == 6

with fitz.open(first) as a, fitz.open(second) as b:
    assert len(a)==len(b)
    assert a.get_toc() == b.get_toc()
    pages=[]
    t42=[]
    for i,(p,q) in enumerate(zip(a,b),1):
        assert p.rect==q.rect and p.get_text()==q.get_text()
        if not p.get_text().strip():raise ValueError(f"Blank page: {i}")
        pl=lambda s: [{k:str(v) for k,v in d.items() if k not in ("xref","id")} for d in s.get_links()]
        assert pl(p)==pl(q)
        px=p.get_pixmap(dpi=105,alpha=False)
        assert px.samples==q.get_pixmap(dpi=105,alpha=False).samples
        pages.append(h(px.samples))
        txt=p.get_text()
        assert not any(token in txt for token in ("$h$","$dh/dt","$r$","$c=(W/A)")),i
        if "Table T42." in txt and "Exact historical band matches" in txt:
            assert all(x in txt for x in ("81.91%","92.11%","66.00%","59.57%","22.22%"))
            t42.append(i)
    assert len(t42)==1,t42
    f8_pages=[p for p in a if "Figure F8. Coverage counts" in p.get_text()]
    assert len(f8_pages)==1 and len(f8_pages[0].get_image_info())==1
    print(json.dumps({"pages":len(a),"table_T42_page":t42[0],"same_text_links_outlines_and_105dpi_pixels":True,
                      "pages_pixel_manifest_sha256":h("".join(pages).encode()), "inherited_body_blocks":len(prior),
                      "cover_text_blocks_updated":2,"inserted_body_blocks":len(current)-len(prior),
                      "tables":tables,"figures":figures,"native_math_objects":math,"preserved_external_and_internal_relationships":len(arcs_a),
                      "new_relationships":len(arcs_b)-len(arcs_a),"docx_sha256":h(first.with_suffix(".docx").read_bytes()),
                      "pdf_sha256":h(first.read_bytes()),"second_pdf_sha256":h(second.read_bytes())},indent=2,sort_keys=True))
