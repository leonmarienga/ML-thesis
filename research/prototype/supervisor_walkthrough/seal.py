"""Create a deterministic walkthrough companion from an exact stage build."""
from hashlib import sha256
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

stage, out = map(Path, sys.argv[1:])
here = Path(__file__).resolve().parent
members = {"index.html": (here/"index.html").read_bytes(), "README.txt":(here/"README.txt").read_bytes()}
assert (stage/"index.html").read_bytes() == members["index.html"]
for line in (here/"MEMBERS.sha256").read_text().splitlines():
    h, name = line.split("  ", 1)
    assert Path(name).name == name and name not in members
    data = (stage/name).read_bytes()
    assert sha256(data).hexdigest() == h, name
    members[name] = data
assert len(members) == 9
members["SHA256SUMS"] = "".join(f"{sha256(x).hexdigest()}  {n}\n" for n,x in sorted(members.items())).encode()
with ZipFile(out, "x", compression=ZIP_DEFLATED, compresslevel=9) as z:
    for n,data in sorted(members.items()):
        info = ZipInfo(n,(2026,12,7,0,0,0))
        info.create_system = 3
        info.external_attr = 0o100644 << 16
        z.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=9)
print(sha256(out.read_bytes()).hexdigest(), out.stat().st_size)
