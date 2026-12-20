"""Reassemble the exact successor from the inspected render and two evidence trees."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import json,sys

archive,native,replay,viewer,output=map(Path,sys.argv[1:])
hexhash=lambda b:sha256(b).hexdigest()
assert hexhash(archive.read_bytes())=="36d3dc6819ee2d0b3c00774dbf3df97d55ac823041643ac5df0de07cee188a7d"
with ZipFile(archive) as z:
    old={n:z.read(n) for n in z.namelist()}
old_hash={l.split("  ",1)[1]:l.split("  ",1)[0] for l in old.pop("SHA256SUMS").decode().splitlines()}
assert set(old)==set(old_hash) and all(hexhash(b)==old_hash[n] for n,b in old.items())
files=dict(old)
for f in ("manuscript/Paired_Support_Repaired.pdf","manuscript/Paired_Support_Repaired.docx"):
    del files[f]
for name, local, pin in (
 ("Comparison_Review_Layout.pdf","Comparison_Review_Layout.pdf","580c970cba49055fff99042264b2b90ff294f92397ab70ed2a3dbd5cb9ddc592"),
 ("Comparison_Review_Layout.docx","Comparison_Review_Layout.docx","33dae484df97245d1148e3cbd5925581bac2f8c56a287391c0d78877371da6f3"),
 ("Manuscript_Source.md","Candidate_Source.md","41fdb967d2759e3d27fe30c9b91f4201bde9a0771dca17c1da47741733e21dc6"),
 ("LOCATORS.json","LOCATORS.json",None),("REVIEW_MAP.md","REVIEW_MAP.md",None)):
    data=(native/local).read_bytes()
    if pin: assert hexhash(data)==pin
    files["manuscript/"+name]=data
l=json.loads(files["manuscript/LOCATORS.json"])
assert len(l["locators"])==71 and l["pages"]==108
assert l["pdf_sha256"]==hexhash(files["manuscript/Comparison_Review_Layout.pdf"])
assert l["locators"]["Figure B1. The empirical frontier"]==83
man=json.loads((replay/"ADDON_INPUTS.json").read_bytes())
addons=["ADDON_INPUTS.json","ADDON_MANIFEST_SHA256.txt","ADDON_TRANSCRIPT.txt","Comparison_Evidence.executed.ipynb","addon_cells.py","replay.py","REPORT.md"]
files.update({"comparison_notebook/"+n:(replay/n).read_bytes() for n in addons})
for item in man["entries"]:
    n=item["local"]
    assert n.startswith("sources/research/") and ".." not in n.split("/")
    data=(replay/n).read_bytes()
    assert len(data)==item["bytes"] and hexhash(data)==item["sha256"]
    files["comparison_notebook/"+n]=data
assert len(man["entries"])==11
for n in ("Viewer.html","REPORT.md","fixtures/aggregate-demo.csv"):
    data=(viewer/n).read_bytes()
    if n=="Viewer.html":assert hexhash(data)=="ef42cbc7392262b0cd894e1bf19e7a8cb2aee290097b21e94372fc9fbfb64a58"
    files["prototype/comparison/"+n]=data
landing=old["START_HERE.html"].decode()
edits={
 "Paired Evidence and Logistics Review Edition":"Model Comparison and Evidence Review Edition",
 "104-page PDF":"108-page PDF",
 "Paired_Support_Repaired.pdf":"Comparison_Review_Layout.pdf",
 "Paired_Support_Repaired.docx":"Comparison_Review_Layout.docx",
 "#page=103":"#page=107",
 "pages 103–104":"pages 107–108",
 "</ul><p>Notices are not proof":"<li><a href=\"prototype/comparison/Viewer.html\">Preview aggregate funding comparisons and a local CSV import</a> (logic tested; real-browser acceptance pending).</li>\n</ul><p>Notices are not proof",
 "<li><a href=\"supplement/REPORT.md\">Verify the post-T42 evidence supplement</a>.</li>":"<li><a href=\"comparison_notebook/Comparison_Evidence.executed.ipynb\">Open the four-cell comparison evidence supplement</a> (<a href=\"comparison_notebook/REPORT.md\">scope and replay</a>; executed with Python and Node, not a Jupyter server).</li>\n<li><a href=\"supplement/REPORT.md\">Read the archived post-T42 verification receipt</a>.</li>",
}
for src,tgt in edits.items():
    assert src in landing,src
    landing=landing.replace(src,tgt)
files["START_HERE.html"]=landing.encode()
files["SHA256SUMS"]="".join(f"{hexhash(files[n])}  {n}\n" for n in sorted(files)).encode()
with ZipFile(output,"w",compression=ZIP_DEFLATED,compresslevel=9) as z:
    for n,data in sorted(files.items()):
        info=ZipInfo(n,(2026,12,20,0,0,0))
        info.compress_type=ZIP_DEFLATED
        info.external_attr=0o644<<16
        z.writestr(info,data,compresslevel=9)
print(f"{len(files)} members, {output.stat().st_size} bytes, SHA-256 {hexhash(output.read_bytes())}")
