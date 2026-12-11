"""Generate all-page overview sheets, plus reading-scale changed-page proof."""
from pathlib import Path
from sys import argv
import json
import fitz
from PIL import Image,ImageDraw
pdf=fitz.open(argv[1]); meta=json.loads(Path(argv[2]).read_text())
out=Path(argv[3]); out.mkdir(exist_ok=True)
for start in range(0,len(pdf),12):
    sheet=Image.new("RGB",(1020,1128),"#dce3e8")
    for i,page in enumerate(pdf[start:start+12]):
        pix=page.get_pixmap(matrix=fitz.Matrix(.40,.40),alpha=False)
        x,y=8+i%4*253,8+i//4*372
        sheet.paste(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),(x,y))
        ImageDraw.Draw(sheet).text((x+3,y+pix.height+5),str(page.number+1),fill="black")
    sheet.save(out/f"contact-{start+1:02d}.png")
for i in {p for values in meta["sections"].values() for p in values} | {23}:
    pdf[i-1].get_pixmap(matrix=fitz.Matrix(1.35,1.35),alpha=False).save(out/f"detail-{i:02d}.png")
