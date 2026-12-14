"""Map every table caption and figure in the exact PDF, and screen page bounds."""
import hashlib
import json
from pathlib import Path
import re
import sys
import fitz

source=Path(sys.argv[1])
def ptr(p,bbox):return [p.number+1,tuple(round(float(v),2) for v in bbox)]
with fitz.open(source) as doc:
    assert len(doc)==92 and len({tuple(p.rect) for p in doc})==1
    table_start=[]
    figures=[]
    image_pages=[]
    chapters=[]
    captions=[]
    for p in doc:
        num=p.number+1
        assert len(p.get_text("words"))>10
        for x0,y0,x1,y1,*_ in p.get_text("words"):
            # Deliberately broader than chapter margins: catches obvious clipping,
            # not every possible overlap or font issue.
            assert 36<=x0<x1<=p.rect.width-28 and 30<=y0<y1<=p.rect.height-20, (num,x0,y0,x1,y1)
        pics=p.get_image_info()
        if pics:
            assert len(pics)==1,(num,len(pics))
            r=fitz.Rect(pics[0]["bbox"])
            assert 36<=r.x0<r.x1<=p.rect.width-28 and 30<=r.y0<r.y1<=p.rect.height-20,(num,r)
            image_pages.append(num)
        for line in p.get_text().splitlines():
            no_space=line.strip()
            if m:=re.match(r"^Figure ([A-Z]\d+)\.\s*(.*)$",no_space):
                figures.append((m[1],num))
            elif m:=re.match(r"^Table ([A-Z]\d+)\.\s*(.*)$",no_space):
                table_start.append((m[1],num))
            elif num>4 and (m:=re.match(r"^(T(?:28|29|30|31|32|33))\.\s+",no_space)):
                table_start.append((m[1],num))
            elif no_space=="Post-release evidence on clocks, censored peaks and lot routing (T26)":
                table_start.append(("T26",num))
    assert len(table_start)==45,table_start
    assert len(figures)==11 and len(image_pages)==11
    assert len({k for k,_ in table_start})==44 # Chapter 3 and Appendix T both label a table T1.
    assert dict(figures)["F8"] in image_pages
    for (fid,page),ipage in zip(figures,image_pages,strict=True):
        assert page==ipage,(fid,page,ipage)
    for level,title,page in doc.get_toc():
        if level==1 and re.match(r"Chapter [1-6] ",title):chapters.append((title,page))
    assert len(chapters)==6
    assert ("T42",30) in table_start
    print(json.dumps({"pdf_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),"page_count":len(doc),
                      "chapters":chapters,"figure_and_caption_same_page":figures,"table_caption_pages":table_start,
                      "word_and_image_geometry_outliers":0,"scope":"Counts and page pointers; this does not review every cell for scientific accuracy or online link availability."},
                     sort_keys=True,indent=2))
