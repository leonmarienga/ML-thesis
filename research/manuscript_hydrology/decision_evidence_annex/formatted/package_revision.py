"""Repack checked Word/PDF around the unchanged Navigation edition reviewer assets."""
from pathlib import Path, PurePosixPath
from hashlib import sha256
import json
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

prior, word, pdf, receipt, guide, output = map(Path,sys.argv[1:])
digest=lambda data:sha256(data).hexdigest()
if digest(prior.read_bytes())!="9b0c8f6a689219f431a809b69c3f28ca247406895055004563f881efc46bbb9b":
    raise ValueError("Unexpected Navigation Revision archive")
info=json.loads(receipt.read_bytes())
if digest(word.read_bytes())!=info["word_sha256"] or digest(pdf.read_bytes())!=info["pdf_sha256"]:
    raise ValueError("Word/PDF not matching audited files")
drop={"Consolidated_Research_Edition.pdf","Consolidated_Research_Edition.docx","format-receipt.json","navigation-receipt.json","READ_FIRST.txt","SHA256SUMS"}
with ZipFile(prior) as z:
    assets={name:z.read(name) for name in z.namelist() if name not in drop}
assert len(assets)==66 and sum(n.startswith("evidence/") for n in assets)==61
assert all(not PurePosixPath(n).is_absolute() and ".." not in PurePosixPath(n).parts for n in assets)
files={**assets,word.name:word.read_bytes(),pdf.name:pdf.read_bytes(),"format-receipt.json":receipt.read_bytes(),"READ_FIRST.txt":guide.read_bytes()}
files["SHA256SUMS"]="".join(f"{digest(b)}  {n}\n" for n,b in sorted(files.items())).encode()
with ZipFile(output,"x") as z:
    for n,b in sorted(files.items()):
        record=ZipInfo(n,date_time=(2026,12,1,0,0,0))
        record.external_attr=0o100644 << 16
        z.writestr(record,b,compress_type=ZIP_DEFLATED,compresslevel=9)
with ZipFile(output) as z:
    assert z.testzip() is None and set(z.namelist())==set(files)
    assert all(z.read(n)==b for n,b in files.items())
print(json.dumps({"archive_sha256":digest(output.read_bytes()),"bytes":output.stat().st_size,"members":len(files),"unchanged_assets":len(assets),"evidence_inputs":61},indent=2))
