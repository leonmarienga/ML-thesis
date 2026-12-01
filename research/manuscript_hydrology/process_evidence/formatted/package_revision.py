from hashlib import sha256
import json
from pathlib import Path,PurePosixPath
import sys
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

previous,word,pdf,receipt,guide,m,l,rq5,output=map(Path,sys.argv[1:])
dig=lambda d:sha256(d).hexdigest()
assert dig(previous.read_bytes())=="01673530d100d75e6976f65afe4ea46f1ce52e02650c720b63432b2c0ae8aaf0"
s=json.loads(receipt.read_bytes())
assert dig(word.read_bytes())==s["word_sha256"] and dig(pdf.read_bytes())==s["pdf_sha256"]
drop={"Decision_Evidence_Revision.docx","Decision_Evidence_Revision.pdf","format-receipt.json","READ_FIRST.txt","SHA256SUMS"}
with ZipFile(previous) as z:
    assets={k:z.read(k) for k in z.namelist() if k not in drop}
assert len(assets)==66 and sum(k.startswith("evidence/") for k in assets)==61
m_files=("INPUT_SHA256SUMS","Appendix_M_Replay.ipynb","Appendix_M_Replay.executed.ipynb","build_notebook.py","run_notebook.py","observed-python312.constraints")
add={f"process-replay/{k}":(m/k).read_bytes() for k in m_files}
rows=(m/"INPUT_SHA256SUMS").read_text().splitlines()
assert len(rows)==30
for line in rows:
    expected,p=line.split("  ",1)
    p=PurePosixPath(p)
    assert not p.is_absolute() and ".." not in p.parts
    raw=(m/"evidence"/p).read_bytes()
    assert dig(raw)==expected
    add["process-replay/evidence/"+str(p)]=raw
assert len(add)==36
l_bytes=l.read_bytes()
rq5_bytes=rq5.read_bytes()
assert dig(rq5_bytes)=="bfd2f713327a21bfea61bcd73fe15b2bd464f1f55aadc317041ff0c926d4fa34"
files={**assets,**add,word.name:word.read_bytes(),pdf.name:pdf.read_bytes(),
       "format-receipt.json":receipt.read_bytes(),"READ_FIRST.txt":guide.read_bytes(),
       "Appendix_L_Replay.zip":l_bytes,"prototype-rq5.html":rq5_bytes}
files["SHA256SUMS"]="".join(f"{dig(v)}  {n}\n" for n,v in sorted(files.items())).encode()
with ZipFile(output,"x") as z:
    for n,b in sorted(files.items()):
        assert not PurePosixPath(n).is_absolute() and ".." not in PurePosixPath(n).parts
        record=ZipInfo(n,date_time=(2026,12,1,0,0,0))
        record.external_attr=0o100644 << 16
        z.writestr(record,b,compress_type=ZIP_DEFLATED,compresslevel=9)
with ZipFile(output) as z:
    assert z.testzip() is None and set(z.namelist())==set(files)
    assert all(z.read(n)==v for n,v in files.items())
print(json.dumps({"archive_sha256":dig(output.read_bytes()),"bytes":output.stat().st_size,
                  "members":len(files),"unchanged_assets":len(assets),"appendix_m_inputs":len(rows),
                  "appendix_l_zip_sha256":dig(l_bytes),"rq5_viewer_sha256":dig(rq5_bytes)},indent=2))
