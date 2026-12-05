"""Independent Pandoc structural and table assertions."""
from pathlib import Path
import json
import subprocess
from hashlib import sha256
import sys

def ast(p):
    return json.loads(subprocess.check_output(["pandoc","-f","markdown","-t","json",p]))["blocks"]

def nodes(o,t):
    if isinstance(o,dict):
        if o.get("t")==t:
            yield o["c"]
        for v in o.values():
            yield from nodes(v,t)
    elif isinstance(o,list):
        for i in o:
            yield from nodes(i,t)

def text(o):
    return " ".join(nodes(o,"Str"))

base,out=sys.argv[1:]
a,b=ast(base),ast(out)
i=0
for block in b:
    if i<len(a) and block==a[i]:
        i+=1
assert i==len(a), (i,len(a))
for t in ("Math","Image"):
    assert list(nodes(a,t))==list(nodes(b,t))
def titles(x):
    return [text([h[2]]) for h in nodes(x,"Header")]
assert [t for t in titles(a) if t.startswith("Chapter ")] == [t for t in titles(b) if t.startswith("Chapter ")]
ta,tb=list(nodes(a,"Table")),list(nodes(b,"Table"))
assert len(tb)==len(ta)+1 and ta==tb[:-1]
internal=lambda x:[k[-1][0] for k in nodes(x,"Link") if k[-1][0].startswith("#")]
assert internal(a)==internal(b)
r=text(tb[-1])
for token in ("USGS-002","128 miles","165.6503-mile","1.008 to 0.612","1.167 to 2.753",
              "80–100%","50–70%","one unmet crate"):
    assert token in r, token
spec=[l.split("\t") for l in Path(__file__).with_name("EVIDENCE.tsv").read_text().splitlines()]
ref="https://github.com/leonmarienga/ML-thesis/blob/f5eaecc17abe1bf01ad6206ac9ee4443e865a4a5/"
assert sorted(k[-1][0] for k in nodes(tb[-1],"Link"))==sorted(ref+v[1] for v in spec)
assert "Appendix T Geographic support and service thresholds" in titles(b)
print(json.dumps(dict(chapters=6,prior_blocks=i,current_blocks=len(b),
    tables=len(tb),figures=len(list(nodes(b,"Image"))),math_nodes=len(list(nodes(b,"Math"))),
    internal_links=len(internal(b)),new_evidence_links=len(spec),sha256=sha256(Path(out).read_bytes()).hexdigest()),sort_keys=True))
