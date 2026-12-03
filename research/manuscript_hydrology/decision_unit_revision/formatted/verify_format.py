"""Verify the versioned Word/PDF pair, including the rendered destinations."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import math
import re
import sys

from docx import Document
import fitz

word, pdf, prior_pdf = map(Path, sys.argv[1:])
doc = Document(word)
assert len(doc.tables) == 27 and len(doc.inline_shapes) == 11
with ZipFile(word) as z:
    main = z.read("word/document.xml")
    assert main.count(b"<m:oMath>") == 121 and main.count(b"<m:oMathPara>") == 20
    assert b"Decision-unit and admission revision" in main
heads = [p.text for p in doc.paragraphs if p.style.name == "Heading 2"]
assert len([h for h in heads if h.startswith("Chapter ")]) == 6
assert len([h for h in heads if re.match(r"Appendix [A-P] ", h)]) == 16

def links(d):
    return Counter(link["uri"] for page in d for link in page.get_links() if link["kind"] == fitz.LINK_URI)

with fitz.open(pdf) as d, fitz.open(prior_pdf) as b:
    new, old = links(d), links(b)
    assert not (set(old) - set(new)), set(old)-set(new)
    p_sources = {url for url in new if "/81cd53f74768c77f8abc606c87d00f00efcaa3cb/" in url}
    assert len(p_sources) == 7 and not (set(old) & p_sources)
    assert set(new) - set(old) == p_sources
    outline = {name: (page, dest["to"]) for level,name,page,dest in d.get_toc(simple=False) if level==1}
    names = [n for n in outline if re.match(r"Abstract$|References$|Chapter \d|Appendix [A-P] ",n)]
    expected = {(n, "contents"):n for n in names}
    for letter in "DI":
        expected[(f"Appendix {letter}","body")] = next(n for n in names if n.startswith(f"Appendix {letter} "))
    assert len(expected) == 26
    found = []
    for p in d:
        assert 594 < p.rect.width < 597 and 840 < p.rect.height < 844
        for link in p.get_links():
            if link["kind"] == fitz.LINK_URI:
                continue
            assert link["kind"] == fitz.LINK_GOTO
            label = " ".join(p.get_textbox(link["from"]).split())
            key = label, "contents" if p.number < 2 else "body"
            name = expected.pop(key)
            target, point = outline[name]
            assert link["page"]+1 == target and math.dist(tuple(point),tuple(link["to"])) <= 18, (label,target,link)
            found.append({"label":label, "destination":target})
    assert not expected
    page_text = " ".join(" ".join(p.get_text().split()) for p in d)
    for mark in ("830 correct classifications in 912 cases (91.01%)","15.56%","9.38%","24.4534","545 hourly","1,536 fictional","14.06%","FY2025","0.31071","0.32667","0.46592","0.43203","1.284 and 1.405 mm/h","1,000-household cash plan reached zero"):
        assert mark in page_text, mark
    assert "No participant data, ethics approval" in page_text
    for mark in ("65 / 62", "107 / 99", "6.26", "6.43", "14.20 km²", "17:34:38", "72/72", "255 rather than zero",
                 "No rainfall value was used for a forecast comparison"):
        assert mark in page_text, mark
    for mark in ("25.184", "367,037", "0.000041", "0.5%", "−0.90"):
        assert mark in page_text, mark
    o1_pages=[p.number+1 for p in d if "Table O1." in p.get_text() and "25.184" in p.get_text()]
    assert len(o1_pages)==1
    n1_pages = [p.number+1 for p in d if "Table N1." in p.get_text() and "65 / 62" in p.get_text()]
    assert len(n1_pages)==1
    n1 = d[n1_pages[0]-1].get_text()
    assert "107 / 99" in n1 and "First wet" in n1
    p1_pages=[p.number+1 for p in d if "Table P1." in p.get_text() and "0.925" in p.get_text()]
    assert len(p1_pages)==1
    p1=d[p1_pages[0]-1].get_text()
    expected=Counter("0.925 1.250 1.250 0.750 1.250 1.250 1.425 1.390 1.425 1.250 1.390 1.390 1.525 1.470 1.565 1.250 1.470 1.470".split())
    got=Counter(re.findall(r"(?m)^([01]\.\d{3}) *$",p1))
    assert all(got[k]>=v for k,v in expected.items()), got
    assert not [p.number+1 for p in d if len(p.get_text().strip())<50]
    print(json.dumps(dict(pages=len(d), table_p1_page=p1_pages[0], table_p1_values=18, table_o1_page=o1_pages[0], table_n1_page=n1_pages[0],  expected_internal_links=26, matched=found, prior_external_annotations=sum(old.values()),
        unique_new_external_destinations=len(p_sources), tables=len(doc.tables), figures=len(doc.inline_shapes),
        math_objects=121, word_sha256=sha256(word.read_bytes()).hexdigest(),
        pdf_sha256=sha256(pdf.read_bytes()).hexdigest()),indent=2))

