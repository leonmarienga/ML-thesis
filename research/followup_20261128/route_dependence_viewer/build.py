"""Build the offline panel from the exact locked dispatch results."""
import csv
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import sys

source=Path(sys.argv[1])
assert sha256(source.read_bytes()).hexdigest()=="cbb588da651b5398e89b1dcdf41b20488a884e971d3db86230be08f13c58c254"
rows=list(csv.DictReader(source.open(newline="")))
pairs=((375,375),(450,450),(500,500),(500,375))
d=[]
for n,m in pairs:
    plans=[]
    for rule in ("independent","ambiguity_aware"):
        matches=[r for r in rows if F(r["p_a"])*625==n and F(r["p_b"])*625==m and r["rule"]==rule]
        assert {r["law"] for r in matches}=={"lower","independent","upper"} and len(matches)==3
        candidates={tuple(int(r[k]) for k in ("protected_a","protected_b","contingent_a","contingent_b")) for r in matches}
        assert len(candidates)==1
        a,b,c,e=next(iter(candidates))
        assert 2*(a+b)+c+e<=10 and 0<=a<=2 and 0<=b<=2 and c>=0 and e>=0
        plans.append([a,b,c,e])
    d.append(dict(n=n,m=m,plans=plans))
template=Path(__file__).with_name("viewer.template.html").read_text()
assert template.count("__STUDY__")==1 and len(rows)==24
Path(sys.argv[2]).write_text(template.replace("__STUDY__",json.dumps(d,separators=(",",":"))))
