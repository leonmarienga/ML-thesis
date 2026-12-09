"""Advance the hashed Decision Assurance Word builder without changing its assets."""
from hashlib import sha256
from pathlib import Path
import sys

parent,out=map(Path,sys.argv[1:])
raw=parent.read_bytes()
if sha256(raw).hexdigest()!='408192d24ac79e5a65251ca8e349298a65d8d671255b72f914f8071c546d7a46':
    raise ValueError('Word builder pin mismatch')
s=raw.decode()
def edit(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b,1)
edit('08f43bc16b1734476dd3c2e521b140e2fc7e77da169e4b4959a354b35c576b81','ad12139cc133b0144602e94232cf995be41ad9f31ab465c331037d9e18a01dc3')
edit('Decision assurance revision, 9 December 2026 (manuscript source; not formal submission)','Joint baseline revision, 9 December 2026 (source draft; not formal submission)')
edit('Decision assurance revision, 9 December 2026 (supervisor-review candidate; not formal submission)','Joint baseline revision, 9 December 2026 (supervisor-review proof; not formal submission)')
edit('Decision assurance revision for supervisor review','Joint baseline revision for supervisor review')
edit('            "\\n- **Q1.**', '''            "\\n- **T26.** Post-release evidence on clocks, censored peaks and lot routing"
            "\\n- **T27.** Verified baseline diagnostics"
            "\\n- **Q1.**''')
edit('    require("$" not in part, "Unconverted section 3.19 math")',r'''    prefix, heading, tail = part.partition("### 3.24 ")
    require(bool(heading), "Expected new methods sections")
    tail, substitutions = re.subn(r"\$([^$\n]+)\$",lambda m:r"\(" + m[1] + r"\)",tail)
    require(substitutions==6,"Expected six native math insertions")
    part=prefix+heading+tail
    require("$" not in part, "Unconverted chapter 3 math")''')
edit('        for section in doc.sections:', '''        for header,w in (("Research question and evidence",(1.35,2.78,2.34)),
                         ("Evidence or experiment",(1.28,2.86,2.33))):
            options=[t for t in doc.tables if len(t.columns)==3 and t.cell(0,0).text.strip()==header]
            require(len(options)==1 and len(options[0].rows)==5,"Missing new comparison: "+header)
            t=options[0]
            t.autofit=False
            for j,x in enumerate(w):
                t.columns[j].width=Inches(x)
                for row in t.rows: row.cells[j].width=Inches(x)
            for j,row in enumerate(t.rows):
                for cell in row.cells:
                    for para in cell.paragraphs:
                        para.paragraph_format.keep_with_next=j<len(t.rows)-1
        for para in doc.paragraphs:
            if para.style.name=="Table Caption": para.paragraph_format.keep_with_next=True
        for section in doc.sections:''')
edit('len(doc.tables)==36','len(doc.tables)==38')
edit('"tables":36','"tables":38')
with out.open('x') as f: f.write(s)
