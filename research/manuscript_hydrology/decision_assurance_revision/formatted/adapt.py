"""Advance the verified Word builder; preserve all inherited styles and objects."""
from hashlib import sha256
from pathlib import Path
from sys import argv

before, out = map(Path, argv[1:])
raw=before.read_bytes()
if sha256(raw).hexdigest()!="694d3e5a9294f7483eb74f250c72b1de880f201c1af7a950d9a931f73f24aae7":
    raise ValueError("unexpected parent Word builder")
src=raw.decode()
changes=(
 ("be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910",
  "08f43bc16b1734476dd3c2e521b140e2fc7e77da169e4b4959a354b35c576b81"),
 ("Evidence thresholds revision, 8 December 2026", "Decision assurance revision, 9 December 2026"),
 ("Evidence thresholds revision for supervisor review","Decision assurance revision for supervisor review"),
 ("len(doc.tables)==35","len(doc.tables)==36"),
 ('"tables":35','"tables":36'),
 ("        for section in doc.sections:",'''        t25=[t for t in doc.tables if len(t.columns)==3
             and t.cell(0,0).text.strip()=="Evidence"
             and t.cell(0,1).text.strip()=="Verified result"]
        require(len(t25)==1 and len(t25[0].rows)==9,"Expected the editable T25 comparison")
        result=t25[0]
        result.autofit=False
        for j,w in enumerate((1.28,2.76,2.43)):
            result.columns[j].width=Inches(w)
            for row in result.rows:
                row.cells[j].width=Inches(w)
        for row in result.rows[:-1]:
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.paragraph_format.keep_with_next=True
        for section in doc.sections:'''),
)
for a,b in changes:
    if a=="Evidence thresholds revision, 8 December 2026":
        assert src.count(a)==2
        src=src.replace(a,b)
    else:
        assert src.count(a)==1,a
        src=src.replace(a,b,1)
with out.open("x") as f:
    f.write(src)
