"""Compare parsed source structure without relying on the text builder."""
from collections import Counter
from difflib import SequenceMatcher
import json
from pathlib import Path
import re
import subprocess
import sys

def read(path):
    return json.loads(subprocess.check_output(["pandoc","-f","markdown","-t","json",path]))

def count(obj):
    c = Counter()
    def walk(x):
        if isinstance(x, list):
            for i in x:
                walk(i)
        if isinstance(x, dict):
            if "t" in x:
                c[x["t"]] += 1
            for v in x.values():
                walk(v)
    walk(obj)
    return c

a,b = map(read,sys.argv[1:])
assert a["meta"] == b["meta"]
old,new = a["blocks"],b["blocks"]
sm = SequenceMatcher(a=[json.dumps(x,sort_keys=True) for x in old],
                     b=[json.dumps(x,sort_keys=True) for x in new], autojunk=False)
d = [(t,f,g,h,i) for t,f,g,h,i in sm.get_opcodes() if t != "equal"]
expected_altered = ["Para","BulletList"]
changed = [x for t,f,g,_,_ in d for x in old[f:g]]
assert [x["t"] for x in changed] == expected_altered, d
al,bl=map(count,(old,new))
assert (al["Image"],al["Math"]) == (bl["Image"],bl["Math"])
assert bl["Table"] == al["Table"]+1
assert bl["Header"] == al["Header"]+3
src=Path(sys.argv[2]).read_text()
assert re.findall(r"^## Chapter ([1-6]) ",src,re.M) == list("123456")
assert src.count("830 of 912 historical cases (91.01%)")==1
assert "All 143 reserved FY2025 outcomes remain unopened." in src
assert src.count("Follow-up evidence checks and their interpretation limits")==2
print(json.dumps(dict(old_blocks=len(old),new_blocks=len(new),
                      prior_blocks_exact=len(old)-len(changed),
                      changed_prior_types=[x["t"] for x in changed],
                      six_chapters=True,
                      images=bl["Image"],math_nodes=bl["Math"],
                      tables_before=al["Table"],tables_after=bl["Table"],
                      new_headings=bl["Header"]-al["Header"]),indent=2,sort_keys=True))
