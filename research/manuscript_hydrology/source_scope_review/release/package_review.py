"""Create a deterministic supplemental archive from an exact prior delivered ZIP."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
import json
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

BASE="41f04effdc38e57f67c1e6b8264ebd342ff35117d347695e412d47e39cdfdfa5"
WORD="6e087bd10c36227ee38669ee905fe9511604f0078ad312e087f4b8a1f8405a70"
PDF="7bdca239bcedf0b361c8bcb23428e45898afda6fedc544aed831ef66efe11b3f"
OMIT={"Thesis_Episode_Integrity_Transfer_Revision.docx","Thesis_Episode_Integrity_Transfer_Revision.pdf","READ_FIRST.txt","SHA256SUMS","format-receipt.json","reading-copy.html","Manuscript_Source.md","THESIS_COMPLETION_CHECKLIST.md"}

def digest(b):
    return sha256(b).hexdigest()

def safe(s):
    p=PurePosixPath(s)
    return s==p.as_posix() and not p.is_absolute() and '..' not in p.parts and '\\' not in s

def pack(old,stage,doc,pdf,output):
    if digest(old.read_bytes())!=BASE: raise ValueError("Wrong prior archive")
    with ZipFile(old) as f:
        names=f.namelist()
        if len(names)!=176 or len(set(names))!=176 or not all(map(safe,names)) or f.testzip() is not None:
            raise ValueError("Malformed prior archive")
        known={item.split("  ",1)[1]:item.split("  ",1)[0]
               for item in f.read("SHA256SUMS").decode().splitlines()}
        if set(known)!=set(names)-{"SHA256SUMS"} or any(digest(f.read(n))!=d for n,d in known.items()):
            raise ValueError("Prior checksums differ")
        content={n:f.read(n) for n in names if n not in OMIT}
    retained=len(content)
    pins={n:d for d,n in (x.split("  ",1) for x in Path(__file__).with_name("ADDITIONS_SHA256SUMS").read_text().splitlines())}
    seen=set()
    for f in sorted(stage.rglob("*")):
        if f.is_dir():continue
        n=f.relative_to(stage).as_posix()
        if not safe(n) or f.is_symlink() or n in content or n=="SHA256SUMS":
            raise ValueError("Unexpected addition: "+n)
        data=f.read_bytes()
        if pins.get(n)!=digest(data): raise ValueError("Unsealed addition: "+n)
        seen.add(n)
        content[n]=data
    if seen!=pins.keys(): raise ValueError("Missing sealed addition")
    for f,want in ((doc,WORD),(pdf,PDF)):
        data=f.read_bytes()
        if digest(data)!=want or f.name in content:
            raise ValueError("Wrong formatted file: "+f.name)
        content[f.name]=data
    expected={"READ_FIRST.txt","format-receipt.json","reading-copy.html","Manuscript_Source.md",
              "appendix-q/appendix_q.executed.ipynb","appendix-r/TRANSFER_BOUNDARY.patch",
              "appendix-s/notebook/Appendix_S.executed.ipynb","appendix-t/notebook/Appendix_T.executed.ipynb",
              "viewer-joint-reserve.html","viewer-service-thresholds.html","replay-portable.py"}
    if not expected<=content.keys():
        raise ValueError(f"Missing requested content: {expected-content.keys()}")
    content["SHA256SUMS"]=("".join(f"{digest(data)}  {n}\n" for n,data in sorted(content.items()))).encode()
    with ZipFile(output,"x",compression=ZIP_DEFLATED,compresslevel=9) as f:
        for n,data in sorted(content.items()):
            info=ZipInfo(n,date_time=(2026,12,5,0,0,0))
            info.compress_type=ZIP_DEFLATED
            info.external_attr=0o100644<<16
            f.writestr(info,data,compresslevel=9)
    print(json.dumps(dict(bytes=output.stat().st_size, sha256=digest(output.read_bytes()), files=len(content),
            retained_prior=retained,checksummed=len(content)-1),sort_keys=True))

if __name__=="__main__":
    pack(*(Path(s) for s in sys.argv[1:]))
