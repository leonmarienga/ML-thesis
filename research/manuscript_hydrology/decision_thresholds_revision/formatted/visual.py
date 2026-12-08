"""Proof page contact sheets and higher-resolution boundary/changed-page review."""
from pathlib import Path
from sys import argv
from PIL import Image,ImageDraw
import fitz
p=fitz.open(argv[1])
d=Path(argv[2]);d.mkdir(exist_ok=True)
for a in range(0,len(p),16):
    sheet=Image.new("RGB",(944,1370),"#d4dce2")
    draw=ImageDraw.Draw(sheet)
    for i,pg in enumerate(p[a:a+16]):
        pix=pg.get_pixmap(matrix=fitz.Matrix(.36,.36),alpha=False)
        x=10+i%4*235; y=9+i//4*340
        sheet.paste(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),(x,y))
        draw.text((x,y+pix.height+2),str(pg.number+1),fill="#182735")
    sheet.save(d/f"contact-{a+1:02d}.png")
for n in (1,3,19,20,21,34,35,36,40,41,42,43,44,45,46,69):
    p[n-1].get_pixmap(matrix=fitz.Matrix(1.18,1.18),alpha=False).save(d/f"detail-{n:02d}.png")
