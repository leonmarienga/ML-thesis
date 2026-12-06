"""Re-pin the offline reader to the exact warning-clock revision."""
from hashlib import sha256
from pathlib import Path
import sys
before, target = map(Path, sys.argv[1:])
data = before.read_bytes()
assert sha256(data).hexdigest() == "bf55f8fb37a7a17da9a0196fe8c52ff64e30f342bd553df3eb5c469621d2e3b8"
for old, new in (
    (b"7aed49514aa756796d72f84e7bd0cde198fea744cfa9f60dcd1775783f31045a", b"46f2a8c8040907d6eadbe6f58f2e3a4e7ce1ba017b094b4f84fce6a30904c056"),
    (b"Warning timing, immediate relief safeguards and conclusions, 6 December 2026", b"Warning clock and gauge evidence revision, 6 December 2026"),
    (b"pagetitle=Warning timing, immediate relief safeguards and conclusions", b"pagetitle=Warning clock and gauge evidence"),
):
    assert data.count(old) == 1
    data = data.replace(old, new, 1)
target.write_bytes(data)
