"""Apply a scoped presentation update to the previously proved Word builder."""
from hashlib import sha1
from pathlib import Path
import sys

def make(before,out):
    b=before.read_bytes()
    expected="39e86113bc9966d4ab1577af7d9a66057244dce5"
    if sha1(f"blob {len(b)}\0".encode()+b).hexdigest()!=expected:
        raise ValueError("Parent formatting builder differs")
    x=b.decode("utf-8")
    changes=(
      ("86fc4c8779623fa198d3afd4e2e949a283997afd8dce25d45c8ba9403a87f56d","be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910"),
      ("Decision-unit and admission revision, 3 December 2026 (manuscript source; not formal submission)","Evidence thresholds revision, 8 December 2026 (manuscript source; not formal submission)"),
      ("Reference sensitivity and durable review revision, 8 December 2026 (supervisor-review candidate; not formal submission)","Evidence thresholds revision, 8 December 2026 (supervisor-review candidate; not formal submission)"),
      ("Reference sensitivity and durable review revision for supervisor review","Evidence thresholds revision for supervisor review"),
      ('    for old,new in presentation.items():','    for u in ("https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html", "https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_06-32_Mar06.pdf"):\n        require(src.count(u)==1,"Citation URI not unique: "+u)\n        src=src.replace(u,"<"+u+">",1)\n    for old,new in presentation.items():'),
      ('    presentation = {','    t24_list = "- **T24.** Synthetic severity-proxy calibration under prevalence and measurement shift"\n    require(src.count(t24_list)==1,"Unexpected T24 inventory entry")\n    src=src.replace(t24_list+"\\n","",1)\n    presentation = {'),
      ('            "\\n- **T23.** Archived rainfall on the Ahero bridge-proxy catchment"\n', '            "\\n- **T23.** Archived rainfall on the Ahero bridge-proxy catchment"\n            "\\n- **T24.** Synthetic severity-proxy calibration under prevalence and measurement shift"\n'),
      ("        for section in doc.sections:",'''        panels=[t for t in doc.tables if len(t.columns)==5 and t.cell(0,0).text.strip()=="Proxy and deployed severe share"]
        require(len(panels)==1,"Expected the editable T24 comparison")
        panel=panels[0]
        panel.autofit=False
        for j,w in enumerate((2.28,1.02,0.94,1.11,1.12)):
            panel.columns[j].width=Inches(w)
            for row in panel.rows:
                row.cells[j].width=Inches(w)
        for row in panel.rows[:-1]:
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.paragraph_format.keep_with_next=True
        for section in doc.sections:'''),
      ("len(doc.tables)==34","len(doc.tables)==35"),
      ('"tables":34','"tables":35'),
    )
    for a,b in changes:
        if x.count(a)!=1:
            raise ValueError("Formatting anchor changed: "+a[:100])
        x=x.replace(a,b,1)
    with out.open("x",encoding="utf-8") as f: f.write(x)

if __name__=="__main__":
    make(*map(Path,sys.argv[1:]))
