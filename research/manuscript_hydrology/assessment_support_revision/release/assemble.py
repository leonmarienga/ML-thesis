"""Seal the exact T31 overlay while preserving the inherited evidence archive."""
from hashlib import sha256
from pathlib import Path,PurePosixPath
from stat import S_IFMT,S_IFREG
from sys import argv
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

PARENT="a0ff25dd5274fc7368150306f2eb3b9b0da6579db8bb9df22b858bb46ea72bf2"
OVERRIDES={"READ_FIRST.txt","SHA256SUMS"}
def digest(b):return sha256(b).hexdigest()
def check(ok,msg):
    if not ok:raise ValueError(msg)
def fname(a):
    p=PurePosixPath(a)
    return a==p.as_posix() and not p.is_absolute() and ".." not in p.parts and "\\" not in a
def manifest(b):
    pairs=[line.split("  ",1) for line in b.decode().splitlines()]
    r={n:h for h,n in pairs}
    check(len(r)==len(pairs) and all(fname(x) for x in r),"Bad manifest keys")
    return r
def main():
    parent,layer,manifest_path,out=map(Path,argv[1:])
    check(digest(parent.read_bytes())==PARENT,"Wrong predecessor")
    with ZipFile(parent) as z:
        items=z.infolist()
        check(all(fname(i.filename) and not i.is_dir() and S_IFMT(i.external_attr>>16) in (0,S_IFREG) for i in items),"Unsafe ZIP item")
        old={i.filename:z.read(i) for i in items}
        check(len(old)==len(items),"Duplicate ZIP item")
    check(manifest(old["SHA256SUMS"])=={n:digest(v) for n,v in old.items() if n!="SHA256SUMS"},"Predecessor checksum mismatch")
    check(not any(p.is_symlink() for p in layer.rglob("*")),"Symbolic links in overlay")
    updated={p.relative_to(layer).as_posix():p.read_bytes() for p in layer.rglob("*") if p.is_file()}
    expected=manifest(manifest_path.read_bytes())
    check(len(expected)==37 and set(expected)==set(updated),"Unexpected overlay paths")
    check(all(digest(b)==expected[n] for n,b in updated.items()),"Overlay content mismatch")
    check(set(old)&set(updated)=={"READ_FIRST.txt"},"Unexpected predecessor replacement")
    check(all(fname(n) and (n=="READ_FIRST.txt" or n.startswith("assessment-support/")) for n in updated),"Bad overlay path")
    new={**old,**updated}
    for n in OVERRIDES:
        copy="assessment-support/parent/"+n
        check(copy not in new,"Duplicate prior index")
        new[copy]=old[n]
    new["assessment-support/OVERLAY.sha256"]=manifest_path.read_bytes()
    new["SHA256SUMS"]="".join(f"{digest(v)}  {n}\n" for n,v in sorted(new.items()) if n!="SHA256SUMS").encode()
    with ZipFile(out,"x",allowZip64=False) as z:
        for n,b in sorted(new.items()):
            i=ZipInfo(n,(2026,12,11,0,0,0))
            i.external_attr=(S_IFREG|0o644)<<16
            z.writestr(i,b,compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(out) as z:
        check(z.testzip() is None and z.namelist()==sorted(new),"Invalid output ZIP")
        check(all(z.read(n)==b for n,b in new.items()),"Output byte mismatch")
    print(f"{len(new)-1} checksums; {len(old)-len(OVERRIDES)} inherited files unchanged; {len(expected)} pinned overlay files; {len(OVERRIDES)} archived indexes")
if __name__=="__main__":main()
