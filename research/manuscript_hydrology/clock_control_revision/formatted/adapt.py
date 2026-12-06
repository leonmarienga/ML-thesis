"""Pin the prior verified formatter; change only the hash and edition labels."""
import hashlib
from pathlib import Path
import sys
parent, target = map(Path, sys.argv[1:])
data = parent.read_bytes()
assert hashlib.sha256(data).hexdigest() == "33166a5be06f20d19483c4673e0bb57a7452af8a2d81d8cee3161539863ea593"
for old, new in (
    (b"7aed49514aa756796d72f84e7bd0cde198fea744cfa9f60dcd1775783f31045a", b"46f2a8c8040907d6eadbe6f58f2e3a4e7ce1ba017b094b4f84fce6a30904c056"),
    (b"Warning timing, immediate relief safeguards and conclusions, 6 December 2026", b"Warning clock and gauge evidence revision, 6 December 2026"),
    (b"Warning timing, immediate relief safeguards and conclusions for supervisor review", b"Warning clock and gauge evidence revision for supervisor review"),
):
    assert data.count(old) == 1
    data = data.replace(old, new, 1)
target.write_bytes(data)
