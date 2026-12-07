"""Rebase the verified formatter without altering layouts or evidence."""
from hashlib import sha256
from pathlib import Path
from sys import argv
prior, out = map(Path, argv[1:])
data = prior.read_bytes()
assert sha256(data).hexdigest() == "2509890b2ff40a9e92fc893b2331a1a3ebcb2572dd61ee3f07365b98cbc4f19c"
for old, new in (
    (b"46f2a8c8040907d6eadbe6f58f2e3a4e7ce1ba017b094b4f84fce6a30904c056", b"6c089c750b161ad2c1ed828e3f38a60fba612aee07d7909b9fba34608c2ddcbe"),
    (b"Warning clock and gauge evidence revision, 6 December 2026", b"Gauge sampling and allocation objectives revision, 7 December 2026"),
    (b"Warning clock and gauge evidence revision for supervisor review", b"Gauge sampling and allocation objectives revision for supervisor review"),
):
    assert data.count(old) == 1
    data = data.replace(old,new,1)
out.write_bytes(data)
