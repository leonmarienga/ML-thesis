"""Check preservation and exact new destinations through Pandoc's actual AST."""
import collections
import hashlib
import json
from pathlib import Path
import re
import sys

p,newp,source=map(Path,sys.argv[1:])
pre,post=(json.loads(x.read_text()) for x in (p,newp))
def nodes(x,kind):
    if isinstance(x,dict):
        if x.get("t")==kind:
            yield x["c"]
        for v in x.values():
            yield from nodes(v,kind)
    elif isinstance(x,list):
        for y in x:
            yield from nodes(y,kind)

def ring(d,k):
    return collections.Counter(json.dumps(x,sort_keys=True) for x in nodes(d,k))

def links(d):
    return collections.Counter(x[-1][0] for x in nodes(d,"Link"))

def header(s):
    return s[1][0]

def check(a,m):
    if not a: raise ValueError(m)

baseline=source.read_text()
check(hashlib.sha256(source.read_bytes()).hexdigest()=="2105aa1e75315b25ce40bf1f92a771baabd9b464f509fdae4edb55ab33959615","revised bytes changed")
check(len(re.findall(r"^## Chapter [1-6]\b",baseline,re.M))==6,"chapters")
check(len(re.findall(r"^## Appendix [A-N]\b",baseline,re.M))==14,"appendices")
check(not re.search(r"@[A-Z_]+@",baseline),"unexpanded placeholders")
check(baseline.count("830/912")>=1 and "91.01%" in baseline and "FY2025 reservation remains unopened" in baseline,"core constraints")
head=[header(h) for h in nodes(post,"Header")]
check(len(head)==len(set(head)),"ambiguous heading destinations")
old_links,new_links=links(pre),links(post)
check(not old_links-new_links,"lost a link")
for link in new_links-old_links:
    if link.startswith("#"): check(link[1:] in head,"bad new heading destination "+link)
check(len(list(nodes(post,"Table")))==len(list(nodes(pre,"Table")))+1,"table count")
check(not ring(pre,"Table")-ring(post,"Table"),"existing table changed")
check(ring(pre,"Math")==ring(post,"Math"),"formula changed")
check(ring(pre,"Image")==ring(post,"Image"),"figure changed")
check("17:34:38" in baseline and "6 h 40 min 22 s" in baseline and "14.20 km²" in baseline,"authentic evidence")
check("| 400 m | 65 / 62 | 1,136 | 6.26 | 37.54, 167 | +4.70 |" in baseline,"N1 P1")
check("| 600 m | 107 / 99 | 1,094 | 6.43 | 41.93, 108 | +4.70 |" in baseline,"N1 P2")
print(json.dumps({
    "chapters":6,"appendices":14,"tables":len(list(nodes(post,"Table"))),
    "unchanged_equations_inline_or_block":sum(ring(post,"Math").values()),"preserved_figure_nodes":sum(ring(post,"Image").values()),
    "old_link_instances_preserved":sum(old_links.values()),"new_link_instances":sum((new_links-old_links).values()),
    "html_constructs_checked_in":"Pandoc AST; no rendered Word/PDF or browser release check",
    "exact_new_markdown_sha256":hashlib.sha256(source.read_bytes()).hexdigest(),
},indent=2,sort_keys=True))
