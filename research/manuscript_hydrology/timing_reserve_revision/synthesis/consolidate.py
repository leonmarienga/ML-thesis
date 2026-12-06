"""Replace only Chapter 6 in the exact parent manuscript."""
import hashlib
from pathlib import Path
import sys
parent, out = map(Path,sys.argv[1:])
b=parent.read_bytes()
if hashlib.sha256(b).hexdigest()!="c7ee2b6e1850695e6ad789ffbbdd198476f7e006a1990c2e4c5f9c71224a6280":
    raise ValueError("unexpected source")
h=b"## Chapter 6 Conclusion\n"
k=b"## References\n"
if b.count(h)!=1 or b.count(k)!=1:
    raise ValueError("chapter boundaries")
start=b.index(h)
end=b.index(k,start)
if b"\n## " in b[start+len(h):end]:
    raise ValueError("unexpected intervening chapter")
repl=Path(__file__).with_name("CHAPTER_6.md").read_bytes()
if not repl.startswith(h) or not repl.endswith(b"\n\n"):
    raise ValueError("malformed chapter")
out.write_bytes(b[:start]+repl+b[end:])
