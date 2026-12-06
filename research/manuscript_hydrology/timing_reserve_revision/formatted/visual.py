"""Render all pages and the changed sections for visual inspection."""
import hashlib,json,sys
from pathlib import Path
import fitz
from PIL import Image,ImageDraw

old,new,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True)
p,d=fitz.open(old),fitz.open(new)
assert len(p)==61 and len(d)==64
def img(page,scale):
    x=page.get_pixmap(matrix=fitz.Matrix(scale,scale),alpha=False)
    return Image.frombytes("RGB",(x.width,x.height),x.samples)
def sha(page):
    pix=page.get_pixmap(matrix=fitz.Matrix(1,1),clip=fitz.Rect(50,44,552,796),alpha=False)
    return hashlib.sha256(pix.samples).hexdigest()
oldb={sha(x):i+1 for i,x in enumerate(p)}
same=[[i+1,oldb[s]] for i,x in enumerate(d) if (s:=sha(x)) in oldb]
for start in range(0,len(d),16):
    canvas=Image.new("RGB",(1000,1440),"#d8dde2")
    pen=ImageDraw.Draw(canvas)
    for k,i in enumerate(range(start,min(start+16,len(d)))):
        x=k%4*250+5; y=k//4*360+17
        canvas.paste(img(d[i],.39),(x,y))
        pen.text((x,y-13),str(i+1),fill="black")
    canvas.save(out/f"contact-{start+1:02}.png")
changed=(18,19,32,33,36,37,38,64)
for i in changed:
    img(d[i-1],1.10).save(out/f"page-{i:02}.png")
print(json.dumps(dict(visual_contact_pages=len(d),reading_scale_pages=changed,unchanged_body_page_pairs=same),sort_keys=True))
