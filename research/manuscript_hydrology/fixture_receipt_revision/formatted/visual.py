"""Render all contact sheets and changed/boundary pages for human-scale checks."""
from pathlib import Path
from sys import argv
import fitz
from PIL import Image,ImageDraw

pdf=fitz.open(argv[1])
out=Path(argv[2]);out.mkdir(exist_ok=True)
for start in range(0,len(pdf),16):
    canvas=Image.new("RGB",(944,1370),"#d4dce2")
    draw=ImageDraw.Draw(canvas)
    for i,p in enumerate(pdf[start:start+16]):
        pix=p.get_pixmap(matrix=fitz.Matrix(.36,.36),alpha=False)
        x=10+(i%4)*235; y=9+(i//4)*340
        canvas.paste(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),(x,y))
        draw.text((x,y+pix.height+2),str(p.number+1),fill="#182735")
    canvas.save(out/f"contact-{start+1:02d}.png")
for n in (1,3,18,19,20,33,34,35,38,39,40,41,42,43,44,67):
    pdf[n-1].get_pixmap(matrix=fitz.Matrix(1.35,1.35),alpha=False).save(out/f"detail-{n:02d}.png")
