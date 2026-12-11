"""Derive a scoped T30/T31 review formatter from the unmodified T29 formatter."""
from hashlib import sha256
from pathlib import Path
from sys import argv

src,out=map(Path,argv[1:])
data=src.read_bytes()
if sha256(data).hexdigest()!="b1d4f9504a3dce1b8e5da8e2a991bb5eaca9eff54d7a8735cf8b37627bb889cd":
    raise ValueError("Wrong T29 formatter")
s=data.decode()
def edit(old,new):
    global s
    if s.count(old)!=1:
        raise ValueError("Missing or repeated builder anchor: "+old)
    s=s.replace(old,new,1)
edit("eedf2d4569f060f72f4b9471955854ab1d033b340b92d06b6ac3e87c672e9600","0680e8759a00b4f9914db885abd3f12d1a096bff4400c3ec96e595af1798779a")
edit("Evidence units and validation revision, 10 December 2026 (supervisor-review proof; not formal submission)",
     "Evidence support and oversight revision, 11 December 2026 (supervisor-review proof; not formal submission)")
edit("Evidence units and validation revision for supervisor review","Evidence support and oversight revision for supervisor review")
x='            "\\n- **T29.** Edition, endpoint and dependence checks"'
edit(x,x+'\n            "\\n- **T30.** Mission-report timing, feature visibility and incomplete outcome verification"\n'
     '            "\\n- **T31.** Evidence-support and missingness checks for physical comparison, service and oversight"')
edit('require(substitutions==12,"Expected twelve native math insertions")',
     'require(substitutions==17,"Expected seventeen native math insertions")')
anchor='        for para in doc.paragraphs:\n            if para.style.name=="Table Caption"'
edit(anchor,'''        for headers,marker,rows,widths in (
            (["Check","Verified result","What remains unresolved"],"Ian operations briefings",5,(1.27,2.90,2.30)),
            (["Evidence and unit","Result","Admission or interpretation limit"],"Ellicott City",6,(1.28,2.97,2.22)),
        ):
            matches=[t for t in doc.tables if len(t.rows)==rows and len(t.columns)==3
                     and [t.cell(0,j).text.strip() for j in range(3)]==headers
                     and marker in t.cell(1,0).text]
            require(len(matches)==1,"Expected one native table: "+marker)
            t=matches[0]
            t.autofit=False
            for j,w in enumerate(widths):
                t.columns[j].width=Inches(w)
                for row in t.rows:
                    row.cells[j].width=Inches(w)
            for j,row in enumerate(t.rows):
                for cell in row.cells:
                    for para in cell.paragraphs:
                        para.paragraph_format.keep_with_next=j<len(t.rows)-1
''' + anchor)
edit("len(doc.tables)==40","len(doc.tables)==42")
edit('"tables":40','"tables":42')
with out.open("x",encoding="utf-8") as f:
    f.write(s)
