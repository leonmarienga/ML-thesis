"""Build the deterministic, dependency-minimal Appendix P reviewer companion."""
from hashlib import sha1,sha256
import json
from pathlib import Path
import sys
from zipfile import ZipFile,ZipInfo,ZIP_STORED

root=Path(__file__).resolve().parent
manifest=json.loads((root/"INPUTS.json").read_text())
files=["REPORT.md","appendix_p.ipynb","replay.py","RUN_RECEIPT.json","INPUTS.json"]
for filename, record in manifest.items():
    name="inputs/"+filename
    data=(root/name).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==record["blob"],filename
    files.append(name)
out=Path(sys.argv[1])
with ZipFile(out,"w",compression=ZIP_STORED) as z:
    for name in sorted(files):
        meta=ZipInfo(name, (2026,12,3,0,0,0))
        meta.external_attr=0o100644<<16
        z.writestr(meta,(root/name).read_bytes())
print(sha256(out.read_bytes()).hexdigest())
