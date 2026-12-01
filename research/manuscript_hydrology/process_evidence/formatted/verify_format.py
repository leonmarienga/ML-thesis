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
assert len(doc.tables) == 24 and len(doc.inline_shapes) == 11
with ZipFile(word) as z:
    main = z.read("word/document.xml")
    assert main.count(b"<m:oMath>") == 121 and main.count(b"<m:oMathPara>") == 20
    assert b"Process and implementation evidence revision" in main
heads = [p.text for p in doc.paragraphs if p.style.name == "Heading 2"]
assert len([h for h in heads if h.startswith("Chapter ")]) == 6
assert len([h for h in heads if re.match(r"Appendix [A-M] ", h)]) == 13

def links(d):
    return Counter(link["uri"] for page in d for link in page.get_links() if link["kind"] == fitz.LINK_URI)

with fitz.open(pdf) as d, fitz.open(prior_pdf) as b:
    new, old = links(d), links(b)
    assert not (old - new)
    assert len(new-old) >= 7 and all(v >= 1 for v in (new-old).values()), new-old
    outline = {name: (page, dest["to"]) for level,name,page,dest in d.get_toc(simple=False) if level==1}
    names = [n for n in outline if re.match(r"Abstract$|References$|Chapter \d|Appendix [A-M] ",n)]
    expected = {(n, "contents"):n for n in names}
    for letter in "DI":
        expected[(f"Appendix {letter}","body")] = next(n for n in names if n.startswith(f"Appendix {letter} "))
    assert len(expected) == 23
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
    print(json.dumps(dict(pages=len(d), expected_internal_links=23, matched=found, prior_external_annotations=sum(old.values()),
        added_external_annotations=sum((new-old).values()), tables=len(doc.tables), figures=len(doc.inline_shapes),
        math_objects=121, word_sha256=sha256(word.read_bytes()).hexdigest(),
        pdf_sha256=sha256(pdf.read_bytes()).hexdigest()),indent=2))
