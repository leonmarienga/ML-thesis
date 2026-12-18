"""Stage the revised replay notebook from a released archive and pinned inputs."""
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

archive, spec, pinned, out = map(Path,sys.argv[1:])
assert sha256(archive.read_bytes()).hexdigest()=="3756fb51cfca9d0775036a466c22c03dce8c36663c73eaea94aa89a500fc27ab"
out.mkdir(exist_ok=False)
with ZipFile(archive) as z:
    names=[n for n in z.namelist() if n.startswith("notebook/")]
    assert len(names)==len(set(names))
    for n in names:
        sub=Path(n).relative_to("notebook")
        assert ".." not in sub.parts and sub.parts
        q=out/sub
        q.parent.mkdir(exist_ok=True,parents=True)
        q.write_bytes(z.read(n))
manifest=out/"INPUTS.json"
m=json.loads(manifest.read_bytes())
for x in json.loads(spec.read_text()):
    target=out/x["local"]
    assert not target.exists()
    data=(pinned/x["local"]).read_bytes()
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==x["git_blob"]
    target.parent.mkdir(exist_ok=True,parents=True)
    target.write_bytes(data)
    m["entries"].append(x | {"bytes":len(data),"sha256":sha256(data).hexdigest()})
m["entries"].sort(key=lambda x:x["local"])
manifest.write_text(json.dumps(m,indent=2,sort_keys=True)+"\n")
cells=out/"cells.py"
c,n=re.subn(r"6f58a397b4f5d49fe6af26dcea492e25fde73e718b1d940c56dbdd0c57ae315f",
    sha256(manifest.read_bytes()).hexdigest(),cells.read_text())
assert n==1
cells.write_text(c+Path(__file__).with_name("extra_cells.py").read_text())
b=out/"build.py"
s=b.read_text()
ending='"Archived Washita increment transfer")'
assert s.count(ending)==1
s=s.replace(ending,'"Archived Washita increment transfer", "Washita temporal aggregation support",\n'
  '          "Fictional paired Brier bounds", "Fictional fixed-workload screen", "KMD source clock arithmetic")')
s=s.replace("and replays two additional computations.","and redraws no model. It also checks peak-support replay, two synthetic paired verification fixtures, and KMD clock arithmetic.")
b.write_text(s)
for name in ["REPLAY_QA.txt","SHA256SUMS","REPORT.md","TRANSCRIPT.txt","Evidence_Companion.executed.ipynb"]:
    (out/name).unlink()
