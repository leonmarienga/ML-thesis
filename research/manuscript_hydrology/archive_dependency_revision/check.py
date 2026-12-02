"""Check retained structure and reconcile Table O1 with the exact study rows."""
from collections import Counter
import csv
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

base, new, md, result_csv = map(Path, sys.argv[1:])
def nodes(x, kind):
    if isinstance(x, list):
        for i in x:
            yield from nodes(i, kind)
    elif isinstance(x, dict):
        if x.get("t") == kind:
            yield x["c"]
        yield from nodes(x.get("c", []), kind)

b,n=(json.loads(h.read_text()) for h in (base,new))
counts={}
for kind,delta in [("Image",0),("Math",0),("Table",1),("Link",4)]:
    old,new=(Counter(json.dumps(x,sort_keys=True) for x in nodes(j["blocks"],kind)) for j in (b,n))
    assert not old-new and sum(new.values())-sum(old.values())==delta,(kind,old-new)
    counts[kind]=sum(new.values())
old_headers=[x[1][0] for x in nodes(b["blocks"],"Header")]
ids=[x[1][0] for x in nodes(n["blocks"],"Header")]
assert len(ids)==len(set(ids))
assert [x for x in ids if x in old_headers]==old_headers
chapters=[i for i in ids if re.match(r"^chapter-[1-6]-",i)]
appendices=[i for i in ids if re.match(r"^appendix-[a-o]-",i)]
assert len(chapters)==6 and len(appendices)==15
assert counts=={"Image":11,"Math":15,"Table":26,"Link":159}
links=[v[-1][0][1:] for v in nodes(n["blocks"],"Link") if v[-1][0].startswith("#")]
assert all(x in ids for x in links)
assert sha256(result_csv.read_bytes()).hexdigest()=="cbb588da651b5398e89b1dcdf41b20488a884e971d3db86230be08f13c58c254"
grid={}
for row in csv.DictReader(result_csv.open(newline="")):
    key=(F(row["p_a"]),F(row["p_b"]),row["rule"],row["law"])
    assert key not in grid
    grid[key]=100*F(row["expected_min"])
seen=set()
for a,b,x,y in re.findall(r"^\| (\d+)%, (\d+)% \| ([\d. /]+) \| ([\d. /]+) \|$",md.read_text(),re.MULTILINE):
    assert (a,b) not in seen
    seen.add((a,b))
    for vals,rule in [(x,"independent"),(y,"ambiguity_aware")]:
        expected=[grid[F(a)/100,F(b)/100,rule,law] for law in ["lower","independent","upper"]]
        assert list(map(F,vals.split("/")))==expected
assert len(seen)==4 and len(grid)==24
print(json.dumps(dict(source_sha256=sha256(md.read_bytes()).hexdigest(),source_bytes=md.stat().st_size,
                      chapter_count=len(chapters),appendix_count=len(appendices),nodes=counts,
                      internal_links=len(links),route_results_crosschecked=len(grid)),indent=2))
