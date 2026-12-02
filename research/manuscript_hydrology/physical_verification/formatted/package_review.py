"""Package the separate Physical Verification review edition from the exact prior ZIP."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from check_appendix_n import check, require

BASE = "0b1093a320e09a95c6683edee856c4ec2518e7773a909cce9fa5c92e0c65e10d"
DROP = {"SHA256SUMS", "READ_FIRST.txt", "Process_Implementation_Revision.docx", "Process_Implementation_Revision.pdf"}

def digest(raw):
    return sha256(raw).hexdigest()

def manifest(names):
    return "".join(f"{digest(data)}  {name}\n" for name,data in sorted(names.items()) if name != "SHA256SUMS").encode()

def read(z):
    paths=z.namelist()
    require(len(paths)==len(set(paths)), "duplicate entry")
    require(all(not p.endswith("/") and ".." not in PurePosixPath(p).parts and
            not PurePosixPath(p).is_absolute() and "\\" not in p for p in paths), "unsafe entry")
    return {p:z.read(p) for p in paths}

def build(prior, work, out):
    raw=prior.read_bytes()
    require(digest(raw)==BASE, "wrong base archive")
    with ZipFile(BytesIO(raw)) as z:
        base=read(z)
    require(len(base)==109 and base["SHA256SUMS"]==manifest(base), "base archive inventory")
    check(work/"appendix-n")
    pins = json.loads((work/"format.json").read_text())
    names={p:data for p,data in base.items() if p not in DROP}
    for suffix in ("docx","pdf"):
        p=f"Physical_Verification_Revision.{suffix}"
        data=(work/(p if suffix=="docx" else f"render/{p}")).read_bytes()
        require(digest(data)==pins[("word" if suffix=="docx" else "pdf")+"_sha256"], p)
        names[p]=data
    names["READ_FIRST.txt"]=(work/"READ_FIRST.txt").read_bytes()
    for p in ("fv1.json","footprint.json","warning.json","beryl.json"):
        names["appendix-n/"+p]=(work/"appendix-n"/p).read_bytes()
    names["appendix-n/check_appendix_n.py"]=(work/"check_appendix_n.py").read_bytes()
    names["SHA256SUMS"]=manifest(names)
    with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
        for p,d in sorted(names.items()):
            info=ZipInfo(p,(2026,12,2,0,0,0))
            info.create_system=3; info.external_attr=0o100644<<16
            z.writestr(info,d,compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(out) as z:
        v=read(z)
        require(v==names and v["SHA256SUMS"]==manifest(v), "release digest check")
    carried=sorted(p for p in base if p not in DROP and base[p]==v[p])
    require(len(carried)==105, "unchanged scope")
    print(json.dumps({"files":len(v),"hashed_members":len(v)-1,
                      "unchanged_base_members":len(carried),"base_sha256":BASE,
                      "archive_sha256":digest(out.read_bytes()),"archive_size":out.stat().st_size},
                     indent=2,sort_keys=True))

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("prior","work","out"):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    build(a.prior,a.work,a.out)
