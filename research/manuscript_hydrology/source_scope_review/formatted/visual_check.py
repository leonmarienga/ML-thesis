"""Rasterize every page; build overview sheets and full-size page crops."""
import json, sys
from pathlib import Path
import fitz
from PIL import Image,ImageDraw

pdf,out=Path(sys.argv[1]),Path(sys.argv[2])
out.mkdir(exist_ok=True)
sheets=[]
with fitz.open(pdf) as doc:
    page_checks=[]
    for i,p in enumerate(doc):
        blocks=[fitz.Rect(b["bbox"]) for b in p.get_text("dict")["blocks"] if b["type"]==0]
        assert blocks and all(p.rect.contains(b) for b in blocks),(i+1,blocks)
        pix=p.get_pixmap(matrix=fitz.Matrix(1.30,1.30),alpha=False)
        pix.save(out/f"page-{i+1:02}.png")
        im=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
        im.thumbnail((245,344))
        if i%16==0:
            s=Image.new("RGB",(1040,1480),"#e5e7eb")
            sheets.append(s)
        x,y=8+(i%4)*260,8+((i%16)//4)*370
        s.paste(im,(x,y))
        ImageDraw.Draw(s).text((x,y+346),f"Page {i+1}", fill="#182230")
        page_checks.append({"page":i+1,"text_blocks":len(blocks),"raster":f"page-{i+1:02}.png"})
    for j,s in enumerate(sheets,1):s.save(out/f"sheet-{j}.jpg",quality=88)
    print(json.dumps({"artboard":"A4","pages_rendered":len(doc),"sheets":len(sheets),
        "min_text_blocks":min(r["text_blocks"] for r in page_checks),
        "text_bboxes_all_inside_page":True},sort_keys=True))
