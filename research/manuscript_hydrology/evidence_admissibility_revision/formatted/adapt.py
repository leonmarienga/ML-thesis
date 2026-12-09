"""Build the presentation recipe without altering the pinned prior recipe."""
from hashlib import sha256
from pathlib import Path
from sys import argv

src,dest=map(Path,argv[1:])
raw=src.read_bytes()
if sha256(raw).hexdigest()!='c3bf7674c478f6dd3f0e4f7932b525150dd793205ad06506c4e5b6095ab46cac':
    raise ValueError('Expected pinned Joint Baseline Word builder')
s=raw.decode()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b,1)
edit('ad12139cc133b0144602e94232cf995be41ad9f31ab465c331037d9e18a01dc3','620488c272bbe25f9cf310612290e9e274d544fa4fa8d9d1e0160d48627b2e52')
edit('Joint baseline revision, 9 December 2026 (source draft; not formal submission)','Evidence admissibility revision, 9 December 2026 (source draft; not formal submission)')
edit('Joint baseline revision, 9 December 2026 (supervisor-review proof; not formal submission)','Evidence admissibility revision, 9 December 2026 (supervisor-review proof; not formal submission)')
edit('Joint baseline revision for supervisor review','Evidence admissibility revision for supervisor review')
edit('            "\\n- **T27.** Verified baseline diagnostics"','            "\\n- **T27.** Verified baseline diagnostics"\n            "\\n- **T28.** Admissibility results before model fitting"')
edit('require(substitutions==6,"Expected six native math insertions")','require(substitutions==10,"Expected ten native math insertions")')
edit('        for para in doc.paragraphs:\n            if para.style.name=="Table Caption"', '''        options=[t for t in doc.tables if len(t.rows)==4 and len(t.columns)==3
                 and [t.cell(0,j).text.strip() for j in range(3)]==["Evidence","Result","Boundary"]
                 and "Dadia 2022" in t.cell(1,0).text]
        require(len(options)==1,"Expected native T28")
        t=options[0]
        t.autofit=False
        for j,w in enumerate((1.26,2.91,2.30)):
            t.columns[j].width=Inches(w)
            for row in t.rows:
                row.cells[j].width=Inches(w)
        for j,row in enumerate(t.rows):
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.paragraph_format.keep_with_next=j<len(t.rows)-1
        for para in doc.paragraphs:
            if para.style.name=="Table Caption"''')
edit('len(doc.tables)==38','len(doc.tables)==39')
edit('"tables":38','"tables":39')
with dest.open('x') as f: f.write(s)
