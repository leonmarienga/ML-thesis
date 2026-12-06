"""Build a deterministic portable review archive from checked, claimed inputs."""
from hashlib import sha256
import json
from pathlib import Path,PurePosixPath
import sys
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
def h(d): return sha256(d).hexdigest()
old,stage,out=map(Path,sys.argv[1:])
assert h(old.read_bytes())=="9c9ce374c08069cd83ea898d183dc68234374b972ea6e155918920a602f715d8"
with ZipFile(old) as z:
    assert len(z.namelist())==len(set(z.namelist()))==299
    prev={n:z.read(n) for n in z.namelist()}
retired={"SHA256SUMS","Thesis_Joint_Route_Risk_And_Validation.docx","Thesis_Joint_Route_Risk_And_Validation.pdf"}
assert retired<=prev.keys()
members={k:v for k,v in prev.items() if k not in retired}
pins={p:h0 for h0,p in (s.split("  ",1) for s in Path(__file__).with_name("ADDITIONS_SHA256SUMS").read_text().splitlines())}
paths={p.relative_to(stage).as_posix() for p in stage.rglob("*") if p.is_file()}
assert paths==pins.keys(), "unexpected staged roster"
for name in sorted(paths):
    assert str(PurePosixPath(name))==name and ".." not in PurePosixPath(name).parts
    data=(stage/name).read_bytes()
    assert h(data)==pins[name],name
    members[name]=data
assert members["appendix-v/parent.md"]==prev["Manuscript_Source.md"]
assert h(members["Manuscript_Source.md"])=="7aed49514aa756796d72f84e7bd0cde198fea744cfa9f60dcd1775783f31045a"
d=members.copy()
members["SHA256SUMS"]="".join(h(data)+"  "+name+"\n" for name,data in sorted(d.items())).encode()
with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
    for name,data in sorted(members.items()):
        info=ZipInfo(name,(2026,12,6,0,0,0));info.compress_type=ZIP_DEFLATED
        info.create_system=3;info.external_attr=0o100644<<16
        z.writestr(info,data,compress_type=ZIP_DEFLATED,compresslevel=9)
print(json.dumps(dict(archive_sha256=h(out.read_bytes()),bytes=out.stat().st_size,
    members=len(members),checked_members=len(d),
    prior_unchanged=sum(k in prev and prev[k]==v for k,v in d.items()),staged=len(paths)),sort_keys=True))
