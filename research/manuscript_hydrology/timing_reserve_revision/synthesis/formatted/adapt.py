"""Bind the verified Appendix V Word formatter to the Chapter 6 synthesis."""
from pathlib import Path
import hashlib,sys
p=Path(sys.argv[1]).read_bytes()
if hashlib.sha256(p).hexdigest()!="8a3b484a0992d4fa374da632ee63db572306a91a2150fb56c6b9b42d4d37a4f1":
    raise ValueError("unexpected parent formatter")
s=p.decode()
for old,new in (
    ("c7ee2b6e1850695e6ad789ffbbdd198476f7e006a1990c2e4c5f9c71224a6280","7aed49514aa756796d72f84e7bd0cde198fea744cfa9f60dcd1775783f31045a"),
    ("Warning timing and immediate relief safeguards revision, 6 December 2026","Warning timing, immediate relief safeguards and conclusions, 6 December 2026"),
    ("Warning timing and immediate relief safeguards revision for supervisor review","Warning timing, immediate relief safeguards and conclusions for supervisor review"),
):
    if s.count(old)!=1:
        raise ValueError("nonunique adaptation anchor: "+old)
    s=s.replace(old,new,1)
Path(sys.argv[2]).write_text(s)
