"""Render every page as a contact sheet plus changed-page details."""
from pathlib import Path
from sys import argv
import fitz
from PIL import Image, ImageDraw
d=fitz.open(argv[1])
out=Path(argv[2]);out.mkdir(exist_ok=True)
for start in range(0,len(d),16):
    contact=Image.new("RGB",(952,1376),"#d4dce2")
    label=ImageDraw.Draw(contact)
    for i,page in enumerate(d[start:start+16]):
        pix=page.get_pixmap(matrix=fitz.Matrix(.37,.37),alpha=False)
        x=8+i%4*238; y=7+i//4*344
        contact.paste(Image.frombytes("RGB",(pix.width,pix.height),pix.samples),(x,y))
        label.text((x,y+pix.height+3),str(page.number+1),fill="black")
    contact.save(out/f"contact-{start+1:02d}.png")
for i in (1,3,19,20,21,35,36,37,41,42,43,44,45,70):
    d[i-1].get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False).save(out/f"detail-{i:02d}.png")
