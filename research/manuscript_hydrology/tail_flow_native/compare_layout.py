"""Find exactly retained page bodies; separately verify all page numbers."""
from pathlib import Path
import fitz,sys,json
from hashlib import sha256
from collections import defaultdict
from PIL import Image,ImageDraw
old,new=(fitz.open(x) for x in sys.argv[1:3])
out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
def raster(p):
    return p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),clip=fitz.Rect(0,0,p.rect.width,794),alpha=False)
def digest(p):
    z=raster(p)
    return sha256(z.samples).hexdigest()
idx=defaultdict(list)
for p in old:idx[digest(p)].append(p.number+1)
retained={}; changed=[]
for p in new:
    k=p.number+1
    h=digest(p)
    # Bottom-right page number; including rendered cover.
    nums=p.get_text(clip=fitz.Rect(485,794,p.rect.width,p.rect.height)).strip()
    assert nums==str(k),(k,nums)
    if h in idx:
        retained[k]=idx[h]
    else:
        changed.append(k)
        raster(p).save(out/f"page-{k:03d}.png")
for i in range(0,len(changed),6):
    grid=Image.new("RGB",(1536,1440),"#ddd"); lab=ImageDraw.Draw(grid)
    for j,n in enumerate(changed[i:i+6]):
        img=Image.open(out/f"page-{n:03d}.png");img.thumbnail((510,699))
        x=512*(j%3); y=720*(j//3)
        grid.paste(img,(x,y+20));lab.text((x+5,y+2),f"PDF {n}",fill="black")
    grid.save(out/f"grid-{i//6+1:02d}.png")
print(json.dumps(dict(baseline_pages=len(old),new_pages=len(new),retained_bodies=retained,changed_bodies=changed,verified_footers=len(new),checked_dpi=108,body_clip_bottom_pt=794),indent=2))
