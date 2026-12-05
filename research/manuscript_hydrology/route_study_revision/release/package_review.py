"""Build a deterministic portable supervisor-review archive from pinned bytes."""
from hashlib import sha256
import json
from pathlib import Path,PurePosixPath
import sys
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

def h(d): return sha256(d).hexdigest()
old,stage,out=map(Path,sys.argv[1:])
assert h(old.read_bytes())=="eb1b7ed65158c85c207b9d31f4c3eab1afa2582c833b44f1939316734e358b12"
assert not out.exists()
with ZipFile(old) as z:
    assert len(z.namelist())==len(set(z.namelist()))==255
    prev={n:z.read(n) for n in z.namelist()}
old_docx="Thesis_Geographic_Support_And_Service_Thresholds.docx"
old_pdf="Thesis_Geographic_Support_And_Service_Thresholds.pdf"
members={k:v for k,v in prev.items() if k not in {"SHA256SUMS",old_docx,old_pdf}}
pins={p:h0 for h0,p in (s.split("  ",1) for s in Path(__file__).with_name("ADDITIONS_SHA256SUMS").read_text().splitlines())}
paths={p.relative_to(stage).as_posix() for p in stage.rglob("*") if p.is_file()}
assert paths==pins.keys()
for name in sorted(paths):
    assert str(PurePosixPath(name))==name and ".." not in PurePosixPath(name).parts
    data=(stage/name).read_bytes()
    assert h(data)==pins[name],name
    members[name]=data
assert members["appendix-u/parent.md"]==prev["Manuscript_Source.md"]
d=members.copy()
members["SHA256SUMS"]="".join(h(data)+"  "+name+"\n" for name,data in sorted(d.items())).encode()
with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
    for name,data in sorted(members.items()):
        info=ZipInfo(name,(2026,12,5,0,0,0));info.compress_type=ZIP_DEFLATED
        info.create_system=3;info.external_attr=0o100644<<16
        z.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=9)
print(json.dumps(dict(archive_sha256=h(out.read_bytes()),bytes=out.stat().st_size,
  members=len(members),checked_members=len(d),
  prior_unchanged=sum(k in prev and prev[k]==v for k,v in d.items()),staged=len(paths)),sort_keys=True))
