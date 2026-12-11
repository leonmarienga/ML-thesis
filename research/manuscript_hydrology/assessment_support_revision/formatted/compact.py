"""Build the pinned reading proof, not a replacement for the full evidence release."""
from hashlib import sha256
from json import loads
from pathlib import Path
from sys import argv
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

root=Path(argv[1])
formats=Path(argv[2]).read_bytes()
meta=loads(formats)
if meta["pages"]!=80:
    raise ValueError("Wrong native proof")
prefix="Thesis_Evidence_Support_and_Oversight"
files={"FORMAT.json":formats,"READ_FIRST.txt":b"Evidence Support and Oversight, supervisor-review formatting proof.\nThis copy contains the 80-page PDF and editable Word, not the reproduction notebook, datasets, or interactive demos. The separate Evidence Units and Validation release retains those artifacts. No institutional submission.\n"}
for ext in ("docx","pdf"):
    name=prefix+"."+ext
    data=(root/name).read_bytes()
    if sha256(data).hexdigest()!=meta["proof_sha256"][ext]:
        raise ValueError("Mismatched native proof: "+name)
    files[name]=data
files["SHA256SUMS"]="".join(f"{sha256(b).hexdigest()}  {n}\n" for n,b in sorted(files.items())).encode()
with ZipFile(argv[3],"x",allowZip64=False) as out:
    for n,b in sorted(files.items()):
        i=ZipInfo(n,date_time=(2026,12,11,0,0,0))
        i.external_attr=0o100644<<16
        out.writestr(i,b,compress_type=ZIP_DEFLATED,compresslevel=9)
