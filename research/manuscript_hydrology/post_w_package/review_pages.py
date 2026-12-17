import hashlib,json,sys
from pathlib import Path
import fitz
from PIL import Image
base,new,out=map(Path,sys.argv[1:])
a,b=fitz.open(base),fitz.open(new)
def render(p):
 return p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),clip=fitz.Rect(0,0,p.rect.width,794),alpha=False)
def digest(p):return hashlib.sha256(p.samples).hexdigest()
prior={digest(render(p)):p.number+1 for p in a}
matches={}; changed=[]
for p in b:
 pix=render(p)
 k=digest(pix)
 if k in prior: matches[p.number+1]=prior[k]
 else:
  changed.append(p.number+1)
  pix.save(out/f'page-{p.number+1:03}.png')
print(json.dumps(dict(raster_comparison="body through y=794pt at 108 dpi; excludes page-number footer",candidate_pages=len(b),exact_body_page_matches=matches,changed_body_pages=changed),indent=2))
