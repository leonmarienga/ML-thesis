from pathlib import Path
from sys import argv
import fitz
from PIL import Image,ImageDraw
doc=fitz.open(argv[1])
out=Path(argv[2]);out.mkdir(exist_ok=True)
for start in range(0,len(doc),16):
    canvas=Image.new("RGB",(944,1340),"#d4dce2")
    draw=ImageDraw.Draw(canvas)
    for i,p in enumerate(doc[start:start+16]):
        pix=p.get_pixmap(matrix=fitz.Matrix(.36,.36),alpha=False)
        x=10+(i%4)*235; y=9+(i//4)*333
        canvas.paste(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),(x,y))
        draw.text((x,y+pix.height+2),str(p.number+1),fill="#182735")
    canvas.save(out/f"contact-{start+1:02d}.png")
for n in (17,18,19,30,33,37,38,39,65):
    doc[n-1].get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False).save(out/f"detail-{n:02d}.png")
