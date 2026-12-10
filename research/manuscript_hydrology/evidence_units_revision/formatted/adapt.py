"""Derive the T29 Word builder from its exact T28 predecessor."""
from hashlib import sha256
from pathlib import Path
from sys import argv
src,dest=map(Path,argv[1:])
raw=src.read_bytes()
if sha256(raw).hexdigest()!='a08ce5c804117f484fe9142ccc48b8699f5d400505733040266371c9fc607c43':
    raise ValueError('Expected exact Evidence Admissibility Word builder')
s=raw.decode()
def edit(old,new):
    global s
    if s.count(old)!=1:
        raise ValueError('Unexpected builder anchor: '+old)
    s=s.replace(old,new,1)

edit('620488c272bbe25f9cf310612290e9e274d544fa4fa8d9d1e0160d48627b2e52',
     'eedf2d4569f060f72f4b9471955854ab1d033b340b92d06b6ac3e87c672e9600')
for label in ('source draft','supervisor-review proof'):
    edit('Evidence admissibility revision, 9 December 2026 ('+label+'; not formal submission)',
         'Evidence units and validation revision, 10 December 2026 ('+label+'; not formal submission)')
edit('Evidence admissibility revision for supervisor review','Evidence units and validation revision for supervisor review')
edit('            "\\n- **T28.** Admissibility results before model fitting"',
     '            "\\n- **T28.** Admissibility results before model fitting"\n'
     '            "\\n- **T29.** Edition, endpoint and dependence checks"')
edit('require(substitutions==10,"Expected ten native math insertions")',
     'require(substitutions==12,"Expected twelve native math insertions")')
edit('        for para in doc.paragraphs:\n            if para.style.name=="Table Caption"', '''        options=[t for t in doc.tables if len(t.rows)==7 and len(t.columns)==3
                 and [t.cell(0,j).text.strip() for j in range(3)]==["Evidence type","Verified result","Interpretation boundary"]
                 and "Rhodes wildfire" in t.cell(1,0).text]
        require(len(options)==1,"Expected native T29")
        t=options[0]
        t.autofit=False
        for j,w in enumerate((1.22,2.94,2.31)):
            t.columns[j].width=Inches(w)
            for row in t.rows:
                row.cells[j].width=Inches(w)
        for j,row in enumerate(t.rows):
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.paragraph_format.keep_with_next=j<len(t.rows)-1
        for para in doc.paragraphs:
            if para.style.name=="Table Caption"''')
edit('len(doc.tables)==39','len(doc.tables)==40')
edit('"tables":39','"tables":40')
with dest.open('x') as f:f.write(s)
