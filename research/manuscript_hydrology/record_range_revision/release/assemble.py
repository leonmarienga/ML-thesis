"""Deterministic successor ZIP with auditable preservation of inherited files."""
from hashlib import sha256
from pathlib import Path, PurePosixPath
from stat import S_ISLNK
from sys import argv
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

parent,overlay,overlay_manifest,out = map(Path,argv[1:])
def digest(b):return sha256(b).hexdigest()
assert digest(parent.read_bytes())=="9e1eb0892a5a55a55cf1767d964b232e88913fa5e15d640b549f28d7f578a7af"
with ZipFile(parent) as z:
    all_names=z.namelist()
    assert len(set(all_names))==len(all_names) and not z.testzip()
    files={}
    for f in z.infolist():
        p=PurePosixPath(f.filename)
        assert not p.is_absolute() and ".." not in p.parts and "\\" not in f.filename
        assert not S_ISLNK(f.external_attr>>16)
        if not f.is_dir():files[f.filename]=z.read(f)
sums=files.pop("SHA256SUMS")
old_manifest=dict((n,h) for h,n in (l.split("  ",1) for l in sums.decode().splitlines()))
assert old_manifest=={n:digest(b) for n,b in files.items()}
added={}
for p in sorted(overlay.rglob("*")):
    assert not p.is_symlink()
    if p.is_file():
        n=p.relative_to(overlay).as_posix()
        assert n in ("START_HERE.html","READ_FIRST.txt") or n.startswith("record-range/")
        if n in files:assert n=="READ_FIRST.txt"
        added[n]=p.read_bytes()
assert {"START_HERE.html","READ_FIRST.txt","record-range/reading-copy.html"}<=added.keys()
assert added["record-range/archived-index/READ_FIRST.txt"]==files["READ_FIRST.txt"]
assert added["record-range/archived-index/SHA256SUMS"]==sums
expected=dict((n,h) for h,n in (l.split("  ",1) for l in overlay_manifest.read_text().splitlines()))
assert expected=={n:digest(b) for n,b in added.items()}, "Overlay manifest mismatch"
payload=files|added
payload["SHA256SUMS"]="".join(f"{digest(b)}  {n}\n" for n,b in sorted(payload.items())).encode()
with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
    for n,b in sorted(payload.items()):
        i=ZipInfo(n,(2026,12,12,0,0,0))
        i.create_system=3
        i.external_attr=0o100644<<16
        i.compress_type=ZIP_DEFLATED
        z.writestr(i,b,compresslevel=9)
print(f"{len(payload)-1} checksummed payloads; {len(files)-1} inherited paths byte-identical; {len(added)} overlay paths.")
