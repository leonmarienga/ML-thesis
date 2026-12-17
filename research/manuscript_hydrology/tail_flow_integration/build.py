from pathlib import Path
from hashlib import sha256
import sys
p=Path(__file__).resolve().parent
base=Path(sys.argv[1]).read_bytes()
assert sha256(base).hexdigest()=="02a5c7e2a5dfe7296d49962fb0bc7b24b66ef3d71638435195830b24a4c08ce4"
out=base
chunks=[]
for fn,anchor in (("03-methods.md","## Chapter 4 Results"),("04-results.md","## Chapter 5 Discussion and limitations"),("05-discussion.md","## Chapter 6 Conclusion")):
    a=anchor.encode()
    f=(p/fn).read_bytes()
    assert out.count(a)==1 and f not in out and f.endswith(b"\n\n")
    out=out.replace(a,f+a)
    chunks.append(f)
orig=out
for f in chunks:
    assert orig.count(f)==1
    orig=orig.replace(f,b"")
assert orig==base
Path(sys.argv[2]).write_bytes(out)
