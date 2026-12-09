"""Independent intake check of the sealed research archive."""
from hashlib import sha256
import json
from pathlib import Path,PurePosixPath
import sys
from zipfile import ZipFile
old,new=map(Path,sys.argv[1:])
with ZipFile(old) as a, ZipFile(new) as b:
    assert b.testzip() is None
    names=b.namelist()
    assert len(names)==len(set(names))==553
    for n in names:
        p=PurePosixPath(n)
        assert not p.is_absolute() and not set(p.parts)&{'.','..'} and '\\' not in n
    roster={n:h for h,n in (l.split('  ',1) for l in b.read('SHA256SUMS').decode().splitlines())}
    assert set(names)-{'SHA256SUMS'}==roster.keys()
    assert all(sha256(b.read(n)).hexdigest()==h for n,h in roster.items())
    keep=[n for n in a.namelist() if n not in ('READ_FIRST.txt','SHA256SUMS')]
    assert len(keep)==507 and all(a.read(n)==b.read(n) for n in keep)
    assert len(set(names)-set(a.namelist()))==44
    assert b'73 A4 pages' in b.read('READ_FIRST.txt')
    assert b'Table T27 notebook' in b.read('READ_FIRST.txt')
    assert b'supervisor review' in b.read('READ_FIRST.txt')
print(json.dumps(dict(archived_payloads=552,unchanged_predecessor_payloads=507,new_members=44,checksums_verified=True),sort_keys=True))
