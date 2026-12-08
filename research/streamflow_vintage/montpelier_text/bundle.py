from itertools import product
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
import sys

names={f"captures/{p}-{d}.{x}" for p,d,x in product(("RVFBTV","FLWBTV","FLSBTV"),range(9,13),("body","headers"))}
out=Path(sys.argv[1])
assert len(names)==24
with ZipFile(out,"x") as z:
    for n in sorted(names):
        f=Path(n)
        assert f.is_file() and not f.is_symlink()
        info=ZipInfo(n,(2026,12,8,0,0,0))
        info.create_system=3
        info.external_attr=0o100644<<16
        z.writestr(info,f.read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=9)
