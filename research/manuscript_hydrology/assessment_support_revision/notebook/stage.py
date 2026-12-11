"""Make a fresh replay root using the notebook's eight pinned snapshots."""
from csv import DictReader
from hashlib import sha1,sha256
from pathlib import Path
from sys import argv

src=Path(__file__).resolve().parent
dst=Path(argv[1])
m=(src/"INPUTS.tsv").read_bytes()
assert sha256(m).hexdigest()=="4be448536cc2924ef1b312d84c41661faf332cf6b9db4d353f6619e428bb6292"
rows=list(DictReader(m.decode().splitlines(),delimiter="\t"))
assert len(rows)==8
d=src/"evidence"
assert {p.name for p in d.iterdir()}=={r["name"] for r in rows}
files={}
for r in rows:
    p=d/r["name"]
    assert p.is_file() and not p.is_symlink()
    b=p.read_bytes()
    assert sha256(b).hexdigest()==r["sha256"]
    assert sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==r["blob"]
    files[r["name"]]=b
dst.mkdir()
(dst/"evidence").mkdir()
(dst/"INPUTS.tsv").write_bytes(m)
for n,b in files.items():
    (dst/"evidence"/n).write_bytes(b)
