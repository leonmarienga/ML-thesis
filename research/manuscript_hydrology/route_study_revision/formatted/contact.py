import fitz,sys
from pathlib import Path
from PIL import Image,ImageDraw

d=fitz.open(sys.argv[1])
root=Path(sys.argv[2]);root.mkdir(exist_ok=True)
paint=lambda p,scale:Image.frombytes("RGB",(p.width,p.height),p.samples)
for start in range(0,len(d),12):
    canvas=Image.new("RGB",(960,1050),"#ccd0d4");pen=ImageDraw.Draw(canvas)
    for k,i in enumerate(range(start,min(start+12,len(d)))):
        p=d[i].get_pixmap(matrix=fitz.Matrix(.39,.39),alpha=False)
        x=(k%4)*240+3;y=(k//4)*350+17
        canvas.paste(paint(p,.39),(x,y));pen.text((x+4,y-13),str(i+1),fill="black")
    canvas.save(root/f"sheet-{start+1:02}.png")
for i in (18,19,30,31,34,35,len(d)):
    p=d[i-1].get_pixmap(matrix=fitz.Matrix(1.05,1.05),alpha=False)
    paint(p,1.05).save(root/f"page-{i:02}.png")
