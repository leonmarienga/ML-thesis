"""Audit the editable DOCX and printed reading copy against the intended scope."""
import argparse
from collections import Counter
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile

import fitz
from docx import Document
from lxml import etree as et

LINK_REF = "38db2e465d025232c2841cda2473570e70cb4283"


def verify(word,printed):
    d=Document(word)
    heads=[p.text for p in d.paragraphs if p.style and p.style.name=="Heading 2"]
    if len(d.tables)!=21 or len(d.inline_shapes)!=11 or d.paragraphs[0].style.name!="Title":
        raise ValueError("DOCX layout structure")
    if re.findall(r"^Chapter (\d)", "\n".join(heads), re.M)!=list("123456") or re.findall(r"^Appendix ([A-Z])", "\n".join(heads), re.M)!=list("ABCDEFGHIJK"):
        raise ValueError("Missing chapters or appendices")
    with ZipFile(word) as z:
        tree=et.fromstring(z.read("word/document.xml"))
        maths=tree.xpath("//*[local-name()='oMath']")
        rel=et.fromstring(z.read("word/_rels/document.xml.rels"))
        urls=[e.attrib["Target"] for e in rel if e.attrib.get("Type","").endswith("/hyperlink")]
        if len(maths)!=106 or sum(LINK_REF in x for x in urls) < 22 or any(not x.startswith("https://") and not x.startswith("http://") for x in urls):
            raise ValueError("DOCX equations or evidence links")
        if z.testzip() is not None:
            raise ValueError("Unreadable DOCX member")
    pdf=fitz.open(printed)
    text=[]; imagepages=Counter()
    margins=[]
    for page in pdf:
        if abs(page.rect.width-595.28)>.2 or abs(page.rect.height-841.89)>.2:
            raise ValueError("PDF page size")
        raw=page.get_text()
        normalized=" ".join(raw.split())
        if len(normalized)<100 or "\uFFFD" in raw or page.get_text(clip=fitz.Rect(0,797,page.rect.width,page.rect.height)).strip()!=str(page.number+1):
            raise ValueError(f"PDF text or page number, page {page.number+1}")
        text.append(raw)
        images=page.get_image_info()
        if images: imagepages[page.number+1]+=len(images)
        lines=[ln for b in page.get_text("dict")["blocks"] if b["type"]==0 for ln in b["lines"]]
        for ln in lines:
            x0,y0,x1,y1=ln["bbox"]
            if x0<55 or x1>page.rect.width-46 or y0<46 or y1>page.rect.height-15:
                raise ValueError(f"Out-of-bounds line on page {page.number+1} at {ln['bbox']}")
        margins.append(min(x["bbox"][0] for x in lines))
    full=" ".join("\n".join(text).split())
    for str0 in ("Table T19.", "Table T20.", "Table T21.", "Table T22.", "0.6086", "1.0476", "539.33", "Appendix J Hydrology and road evidence chain", "4,873.53", "421.92", "$32.179M", "$30.118M", "$30.689M", "$88.095M", "$86.683M", "$19.508M", "11 of 13", "29 false alerts", "Appendix I Funding research evidence map", "91.01%", "$0 to <$100K"):
        if str0 not in full: raise ValueError(f"PDF claim/extraction: {str0}")
    if sum(imagepages.values())!=11:
        raise ValueError("Print missing a figure")
    return {"docx_sha256":hashlib.sha256(word.read_bytes()).hexdigest(),
            "pdf_sha256":hashlib.sha256(printed.read_bytes()).hexdigest(),
            "pdf_pages":len(pdf),"printed_figure_count":sum(imagepages.values()),
            "printed_images_by_page":dict(sorted(imagepages.items())),"pdf_page_size":"A4",
            "pdf_empty_or_clipped_pages":0,"docx_ooxml_math_objects":len(maths),
            "docx_tables":21,"docx_figures":11,"pinned_link_count":sum(LINK_REF in x for x in urls),
            "scope":"Consolidated research edition; no EUL template clearance, no new analysis or validated model."}


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("docx",type=Path)
    p.add_argument("pdf",type=Path)
    x=p.parse_args()
    print(json.dumps(verify(x.docx,x.pdf),sort_keys=True,indent=2))
