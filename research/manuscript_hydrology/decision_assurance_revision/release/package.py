"""Create the deterministic Decision Assurance review archive."""
from hashlib import sha256
import json
from pathlib import Path,PurePosixPath
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from sys import argv
H=lambda b:sha256(b).hexdigest()
old,stage,pins,out=map(Path,argv[1:])
assert H(old.read_bytes())=="0a50642ca3d46a2d259729a3ce7f1edbec18750c084019fd00fa0ea2c5426ef0"
with ZipFile(old) as z:
    assert z.testzip() is None and len(set(z.namelist()))==len(z.namelist())==467
    base={n:z.read(n) for n in z.namelist()}
prev={n:h for h,n in (line.split("  ",1) for line in base.pop("SHA256SUMS").decode().splitlines())}
assert base.keys()==prev.keys() and all(H(base[n])==h for n,h in prev.items())
retired={"Thesis_Evidence_Thresholds_Revision"+s for s in (".docx",".pdf")}
assert retired<=base.keys()
declared={n:h for h,n in (l.split("  ",1) for l in pins.read_text().splitlines())}
roster={p.relative_to(stage).as_posix() for p in stage.rglob("*") if p.is_file() or p.is_symlink()}
changed={"Manuscript_Source.md","reading-copy.html","READ_FIRST.txt","format-receipt.json",
         "THESIS_COMPLETION_CHECKLIST.md","replay-portable.py","reader-build/README.txt","demo-checks/README.txt"}
assert roster==declared.keys() and len(roster)==52 and roster&base.keys()==changed
files={k:v for k,v in base.items() if k not in retired}
for n,h in sorted(declared.items()):
    path=PurePosixPath(n)
    assert not path.is_absolute() and ".." not in path.parts and chr(92) not in n
    p=stage/n
    assert not p.is_symlink() and all(not t.is_symlink() for t in p.parents if t!=stage.parent)
    b=p.read_bytes()
    assert H(b)==h,n
    files[n]=b
assert files["decision-assurance/parent.md"]==base["Manuscript_Source.md"]
assert files["decision-assurance/prior-replay.py"]==base["replay-portable.py"]
protected=[n for n in base if n.startswith(("viewer-","prototype-rq5.","appendix-s/","appendix-t/","appendix-u/","appendix-v/"))]
assert len(protected)==182 and all(files[n]==base[n] for n in protected)
files["SHA256SUMS"]="".join(f"{H(b)}  {n}\n" for n,b in sorted(files.items())).encode()
with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
    for n,b in sorted(files.items()):
        i=ZipInfo(n,(2026,12,9,0,0,0))
        i.create_system=3;i.external_attr=0o100644<<16
        z.writestr(i,b,compress_type=ZIP_DEFLATED,compresslevel=9)
print(json.dumps(dict(sha256=H(out.read_bytes()),bytes=out.stat().st_size,
                      payloads=len(files)-1,protected=len(protected),stage_paths=len(roster)),sort_keys=True))
