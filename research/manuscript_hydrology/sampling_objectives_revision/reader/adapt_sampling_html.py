"""Pin the illustrated, script-free thesis reader to the sampling revision."""
from hashlib import sha256
from pathlib import Path
from sys import argv
parent, out = map(Path, argv[1:])
data = parent.read_bytes()
assert sha256(data).hexdigest() == "0982410f34db3ada380dd3165ed90af97bebf57820873a54d5a2bf6d4c286e03"
for old, new in (
    (b"46f2a8c8040907d6eadbe6f58f2e3a4e7ce1ba017b094b4f84fce6a30904c056", b"6c089c750b161ad2c1ed828e3f38a60fba612aee07d7909b9fba34608c2ddcbe"),
    (b"Warning clock and gauge evidence revision, 6 December 2026", b"Gauge sampling and allocation objectives revision, 7 December 2026"),
    (b"pagetitle=Warning clock and gauge evidence", b"pagetitle=Gauge sampling and allocation objectives"),
):
    assert data.count(old) == 1
    data = data.replace(old,new,1)
out.write_bytes(data)
