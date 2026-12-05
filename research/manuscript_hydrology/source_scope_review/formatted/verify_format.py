"""Verify the content, navigation, print dimensions and page occupancy."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
import json
import math
import re
import sys

from docx import Document
import fitz

word,pdf,q_manifest,r_manifest,s_manifest,t_manifest=map(Path,sys.argv[1:])
doc=Document(word)
assert len(doc.tables)==31 and len(doc.inline_shapes)==11
w="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
with ZipFile(word) as z:
    main=z.read("word/document.xml")
    assert main.count(b"<m:oMath>")==121 and main.count(b"<m:oMathPara>")==20
    assert b"Geographic support and service thresholds revision, 5 December 2026" in main
    xml=etree.fromstring(main)
    anchors=Counter(x.get(w+"anchor") for x in xml.iter(w+"hyperlink") if x.get(w+"anchor"))
    begins={x.get(w+"name"):x for x in xml.iter(w+"bookmarkStart")}
    assert len(anchors)==28 and sum(anchors.values())==30
    assert all(begins[a].getparent().tag==w+"p" for a in anchors)
heads = [p.text for p in doc.paragraphs if p.style.name=="Heading 2"]
assert sum(h.startswith("Chapter ") for h in heads)==6
assert sum(bool(re.match("Appendix [A-T] ",h)) for h in heads)==20

def squish(s):
    return " ".join(s.split())
def table_page(pages,label,tokens):
    result=[i+1 for i,p in enumerate(pages) if label in p and all(x in p for x in tokens)]
    assert len(result)==1,(label,result)
    return result[0]

parsed=json.loads(q_manifest.read_text())
r=json.loads(r_manifest.read_text())
gh="https://github.com/leonmarienga/ML-thesis/blob/"
expected_r={gh+r["source_commit"]+"/"+p for p in r["files"]}
with fitz.open(pdf) as d:
    external=Counter(x["uri"] for p in d for x in p.get_links() if x["kind"]==fitz.LINK_URI)
    assert expected_r<=external.keys()
    ss=json.loads(s_manifest.read_text())
    expected_s={gh+ss["commit"]+"/"+o["path"] for o in ss["evidence"].values()}
    expected_t={gh+"f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5/"+row.split("\t")[1] for row in t_manifest.read_text().splitlines()}
    assert len(expected_s)==7 and len(expected_t)==5 and (expected_s|expected_t)<=external.keys()
    q_pins={v for v in external if "/de5203213320443c6691ba4d3c2c2d6ae7270978/" in v}
    assert q_pins=={gh+parsed["commit"]+"/"+o["path"] for o in parsed["files"]} and len(q_pins)==7
    outline = {name:(page,dest["to"]) for level,name,page,dest in d.get_toc(simple=False) if level==1}
    names=[n for n in outline if re.match(r"Abstract$|References$|Chapter \d|Appendix [A-T] ",n)]
    assert len(names)==28
    expected={n:n for n in names}
    for a in "DI":
        expected["Appendix "+a]=next(n for n in names if n.startswith("Appendix "+a+" "))
    found=[]
    for p in d:
        assert 594<p.rect.width<597 and 840<p.rect.height<844
        for link in p.get_links():
            if link["kind"]==fitz.LINK_URI:
                continue
            assert link["kind"]==fitz.LINK_GOTO
            label=squish(p.get_textbox(link["from"]))
            target,point=outline[expected.pop(label)]
            assert link["page"]+1==target and math.dist(tuple(point),tuple(link["to"]))<=18,(label,target,link)
            found.append({"label":label,"destination":target})
    assert not expected
    pages=[squish(p.get_text()) for p in d]
    assert all(len(p)>=50 for p in pages)
    content=" ".join(pages)
    for x in ("830 correct classifications in 912 cases (91.01%)","FY2025","$291.80 million",
              "3.16 Transfer and comparison gates","4.16 Where candidate evidence did not transfer",
              "5.9 A useful prior is not a transportable result","not formal submission",
              "3.18 Geographic support","4.18 Survey editions","5.11 Guard against changing"):
        assert x in content,x
    p1=table_page(pages,"Table P1.",["0.925","1.390","1.565"])
    q1=table_page(pages,"Table Q1.",["42 / 131","0.050","60.00%","55.00%"])
    r1=table_page(pages,"Table R1.",["0/27 eligible","0/14 for Sinlaku","+0.449","+0.561","12/0/0","GREEN missing"])
    s1=table_page(pages,"Table S1.",["−17.50","6.00","16:44 UTC","180/180","1/64"])
    t1=table_page(pages,"Table T1.",["USGS-002","165.6503","1.008","2.753","80–100%"])
    assert p1<q1<r1<s1<t1
    print(json.dumps(dict(pages=len(d),table_p1=p1,table_q1=q1,table_r1=r1,table_s1=s1,table_t1=t1,contents_and_body_targets=found,
        q_evidence_links=len(q_pins),r_evidence_links=len(expected_r),s_evidence_links=len(expected_s),t_evidence_links=len(expected_t),tables=len(doc.tables),figures=len(doc.inline_shapes),
        word_math=121,word_sha256=sha256(word.read_bytes()).hexdigest(),pdf_sha256=sha256(pdf.read_bytes()).hexdigest()),indent=2))
