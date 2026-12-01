from hashlib import sha256
from pathlib import Path
import json
import sys
p=Path(sys.argv[1]).resolve()
assert sha256((p/"geometry.py").read_bytes()).hexdigest()=="d3eede55dd0b59887794d1909c5a36df3826925fdac95004b23ef0f0839aa8aa"
sys.path.insert(0,str(p))
from geometry import load
g,coords=load(p/"benchmark.zip")
assert len(g)==50 and all(row==g[0] for row in g) and coords==[(400,50),(600,50)]
for dx in (2,10):
    n=dx//2
    z=[sum(g[0][i:i+n])/n for i in range(0,350,n)]
    with Path(f"bed-{dx}.txt").open("w") as f:
        print(len(z),dx,file=f)
        print(*(f"{float(v):.9f}" for v in z),file=f)
print(json.dumps({"warp":"area average, aligned after native crop",
                  "unique_lateral_profiles":1,"bed_files":{f"bed-{d}.txt":sha256(Path(f"bed-{d}.txt").read_bytes()).hexdigest() for d in (2,10)}},
                  indent=2,sort_keys=True))
