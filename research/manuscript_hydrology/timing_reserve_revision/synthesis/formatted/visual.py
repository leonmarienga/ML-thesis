"""Check conclusion structure and render the revised proof for visual review."""
import hashlib,json,sys,zipfile
from pathlib import Path
import fitz
from lxml import etree as E
from PIL import Image,ImageDraw

old,new,word,out=map(Path,sys.argv[1:])
out.mkdir(exist_ok=True)
p,d=fitz.open(old),fitz.open(new)
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
with zipfile.ZipFile(word) as z:
    r=E.fromstring(z.read("word/document.xml"))
    h2=["".join(t.text or "" for t in el.iter(W+"t")) for el in r.iter(W+"p")
        if (s:=el.find(f"{W}pPr/{W}pStyle")) is not None and s.get(W+"val")=="Heading3"]
heads=("6.1 Findings by research question","6.2 Defensible use and next validation")
assert all(h2.count(h)==1 for h in heads)
toc=d.get_toc()
pages=[]
for heading in ("Chapter 6 Conclusion",*heads):
    a=[(level,n) for level,label,n in toc if label==heading]
    assert len(a)==1,heading
    pages.append(a[0][1])
refs=next(n for _,label,n in toc if label=="References")
conclusion=" ".join(" ".join(d[i].get_text().split()) for i in range(pages[0]-1,refs))
for s in ("RQ1:","RQ2:","RQ3:","RQ4:","RQ5:","91.01%","143 reserved FY2025","not for automated funding"):
    assert s in conclusion,s

def pix(page,scale,clip=None):
    return page.get_pixmap(matrix=fitz.Matrix(scale,scale),clip=clip,alpha=False)
def img(page,scale):
    x=pix(page,scale)
    return Image.frombytes("RGB",(x.width,x.height),x.samples)
def sha(page):
    return hashlib.sha256(pix(page,1,fitz.Rect(50,44,552,796)).samples).hexdigest()

oldb={sha(x):i+1 for i,x in enumerate(p)}
same=[[i+1,oldb[s]] for i,x in enumerate(d) if (s:=sha(x)) in oldb]
changed=sorted({1,pages[0],pages[0]+1,refs,len(d)})
for start in range(0,len(d),16):
    canvas=Image.new("RGB",(1000,1440),"#d8dde2")
    pen=ImageDraw.Draw(canvas)
    for k,i in enumerate(range(start,min(start+16,len(d)))):
        x=k%4*250+5; y=k//4*360+17
        canvas.paste(img(d[i],.39),(x,y))
        pen.text((x,y-13),str(i+1),fill="black")
    canvas.save(out/f"contact-{start+1:02}.png")
for i in changed:
    img(d[i-1],1.20).save(out/f"page-{i:02}.png")
print(json.dumps(dict(visual_contact_pages=len(d),reading_scale_pages=changed,conclusion_heading_pages=pages,
    reference_start_page=refs,unchanged_body_page_pairs=same),sort_keys=True))
