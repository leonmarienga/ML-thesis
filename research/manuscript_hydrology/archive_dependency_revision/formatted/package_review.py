"""Deterministically package the Archive and Dependency review release."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path,PurePosixPath
import sys
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

BASE="b145d4371b78187552ef173d9817638781dbf0f95042886f5c615feb39495ca8"
DROP={"SHA256SUMS","READ_FIRST.txt","Physical_Verification_Revision.docx","Physical_Verification_Revision.pdf"}
def digest(b): return sha256(b).hexdigest()
def manifest(files):
    return "".join(f"{digest(v)}  {k}\n" for k,v in sorted(files.items()) if k!="SHA256SUMS").encode()
def read(raw):
    with ZipFile(BytesIO(raw)) as z:
        names=z.namelist()
        assert len(names)==len(set(names))
        assert all(".." not in PurePosixPath(n).parts and not PurePosixPath(n).is_absolute()
                   and not n.endswith("/") and "\\" not in n for n in names)
        assert not z.testzip()
        return {n:z.read(n) for n in names}

old,work,route,viewer,out=map(Path,sys.argv[1:])
raw=old.read_bytes()
assert digest(raw)==BASE
baseline=read(raw)
assert len(baseline)==114 and baseline["SHA256SUMS"]==manifest(baseline)
files={k:v for k,v in baseline.items() if k not in DROP}
assert len(files)==110
pins=json.loads((work/"format.json").read_text())
for ext,key,path in [("docx","word_sha256",work),("pdf","pdf_sha256",work/"render")]:
    name=f"Archive_and_Dependency_Revision.{ext}"
    files[name]=(path/name).read_bytes()
    assert digest(files[name])==pins[key]
for name in ["results.csv","check.py","run.py","PROTOCOL.md"]:
    files["appendix-o/"+name]=(route/name).read_bytes()
assert digest(files["appendix-o/results.csv"])=="cbb588da651b5398e89b1dcdf41b20488a884e971d3db86230be08f13c58c254"
files["viewer-route-dependence.html"]=(viewer/"viewer.html").read_bytes()
assert digest(files["viewer-route-dependence.html"])=="1516cbebdd6040838bc417b407849196b97b6beb5656f4e54fe54dc753710d01"
files["READ_FIRST.txt"]=(work/"READ_FIRST.txt").read_bytes()
files["SHA256SUMS"]=manifest(files)
with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
    for k,v in sorted(files.items()):
        info=ZipInfo(k,(2026,12,2,0,0,0))
        info.create_system=3
        info.external_attr=0o100644<<16
        z.writestr(info,v,compress_type=ZIP_DEFLATED,compresslevel=9)
raw=out.read_bytes()
assert read(raw)==files
print(json.dumps(dict(archive_sha256=digest(raw),archive_size=len(raw),files=len(files),
                      carried_members=110,hashed_members=len(files)-1),indent=2))
