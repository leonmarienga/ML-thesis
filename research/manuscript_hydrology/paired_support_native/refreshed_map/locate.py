"""Rebuild page links from exact text in the repaired successor."""
import fitz, hashlib, json, re, sys
from pathlib import Path
from zipfile import ZipFile

archive,pdf=map(Path,sys.argv[1:])
digest=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
assert digest(archive)=="3756fb51cfca9d0775036a466c22c03dce8c36663c73eaea94aa89a500fc27ab"
assert digest(pdf)=="034eaecbae9c1736b428ac4c30af92e4dd2ceb8945007bae8a7c58ac9ecd7471"
with ZipFile(archive) as z:
    old=json.loads(z.read("manuscript/LOCATORS.json"))["locators"]
d=fitz.open(pdf)
assert len(d)==104
norm=lambda x:" ".join(x.split())
body=[norm(p.get_text()) for p in d]
anchors=list(old)+[
    "3.40 Match the observation","3.41 Paired verification",
    "4.40 Accounting, cadence","4.41 What survives",
    "5.30 Preserve what aggregation","5.31 Separate uncertainty",
    "W.1 Why a finer observation","Figure F6. The matrix",
]
assert len(set(anchors))==len(anchors)
new={}
for k in anchors:
    hits=[i for i,p in enumerate(body,1) if i>=5 and norm(k) in p]
    assert len(hits)==1,(k,hits)
    new[k]=hits[0]
    # Independent page-local search or artifact footer check, plus body-only match.
    p=d[hits[0]-1]
    assert p.get_text(clip=fitz.Rect(485,794,p.rect.width,p.rect.height)).strip()==str(hits[0])
assert new["Appendix W Evidence admission"]==103
assert new["W.5 From units delivered to complete household service"]==104
assert new["Figure F6. The matrix"]==31
data=dict(pdf_sha256=digest(pdf), pages=len(d), locators=new,
          inherited_locators=len(old),changed_inherited=sum(old[k]!=new[k] for k in old))
Path("LOCATORS.json").write_text(json.dumps(data,indent=2,sort_keys=True)+"\n")
head=["# 104-page thesis successor: page map","","For the repaired successor PDF only. This is not the released 100-page archive.","","| Section or exhibit | PDF page |","| --- | ---: |"]
for k,i in sorted(new.items(),key=lambda x:(x[1],x[0])):
    head.append(f"| {k} | [p. {i}]({pdf.name}#page={i}) |")
Path("REVIEW_MAP.md").write_text("\n".join(head)+"\n")
print("Inherited",len(old),"changed",data["changed_inherited"],"total",len(new))
