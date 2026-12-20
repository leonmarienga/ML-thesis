"""Verify page navigation on the 108-page reviewed candidate."""
import hashlib,json,sys
from pathlib import Path
from zipfile import ZipFile
import fitz

archive,pdf,wordpress_receipt=map(Path,sys.argv[1:])
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
assert digest(archive)=="36d3dc6819ee2d0b3c00774dbf3df97d55ac823041643ac5df0de07cee188a7d"
spec=json.loads(wordpress_receipt.read_text())
with ZipFile(archive) as z: old=json.loads(z.read("manuscript/LOCATORS.json"))["locators"]
d=fitz.open(pdf)
assert len(d)==108 and len(old)==58
norm=lambda s:" ".join(s.replace("\u00ad","").split())
body=[norm(p.get_text()) for p in d]
titles=[s[0] for s in spec["sections"]]
anchors=list(old)+titles+["Figure B1. The empirical frontier"]
assert len(anchors)==len(set(anchors))==71
locators={}
for k in anchors:
 hits=[i for i,s in enumerate(body,1) if i>=5 and norm(k) in s]
 assert len(hits)==1,(k,hits)
 locators[k]=hits[0]
for i,p in enumerate(d,1):
 assert p.get_text(clip=fitz.Rect(485,794,p.rect.width,p.rect.height)).strip()==str(i),i
assert locators["Figure F6. The matrix"]==32
assert locators["Figure B1. The empirical frontier"]==83
assert locators["Appendix W Evidence admission"]==107
assert locators["W.5 From units delivered to complete household service"]==108
data=dict(pdf_sha256=digest(pdf),pages=len(d),locators=locators,inherited_locators=len(old),
        changed_inherited=sum(old[k]!=locators[k] for k in old))
Path("LOCATORS.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
head=["# 108-page thesis review candidate: page map","",
      "Locators apply only to the layout-checked candidate. This is not a delivered archive.","",
      "| Section or exhibit | PDF page |","| --- | ---: |"]
for k,i in sorted(locators.items(),key=lambda x:(x[1],x[0])):
 head.append(f"| {k} | [p. {i}]({pdf.name}#page={i}) |")
Path("REVIEW_MAP.md").write_text("\n".join(head)+"\n")
print("Inherited",len(old),"changed",data["changed_inherited"],"total",len(locators))
