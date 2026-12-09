"""Independent manuscript AST/content check; input files are Pandoc JSON outputs."""
import json
from pathlib import Path
import sys

def walk(o, t):
    if isinstance(o,dict):
        if o.get("t")==t: yield o
        for v in o.values(): yield from walk(v,t)
    elif isinstance(o,list):
        for v in o: yield from walk(v,t)

def strings(o):
    return " ".join(n["c"] for n in walk(o,"Str"))

def main(old,new):
    a,b=[json.loads(Path(x).read_text()) for x in (old,new)]
    old_blocks,new_blocks=a["blocks"],b["blocks"]
    assert old_blocks[0]==new_blocks[0]
    assert "Decision assurance revision" in strings(old_blocks[1])
    assert "Decision record revision" in strings(new_blocks[1])
    it=iter(new_blocks[2:])
    assert all(any(q==p for q in it) for p in old_blocks[2:])
    assert len(old_blocks)==559 and len(new_blocks)==570
    assert list(walk(a,"Image"))==list(walk(b,"Image"))
    headers=[strings(h) for h in walk(b,"Header")]
    assert sum(h.startswith("Chapter ") for h in headers)==6
    assert sum("3.24 " in h or "4.24 " in h or "5.17 " in h for h in headers)==3
    old_tables,new_tables=list(walk(a,"Table")),list(walk(b,"Table"))
    added=[n for n in new_tables if n not in old_tables]
    assert len(added)==len(new_tables)-len(old_tables)==1
    t=added[0]
    assert "T26" in strings(t["c"][1])
    assert len(list(walk(t,"Link")))==4
    flat=strings(t)
    assert all(s in flat for s in ("21 calendar cutoffs","0/0/0","4 of 12","232","152","138"))
    assert len(list(walk(b,"Math")))==len(list(walk(a,"Math")))+1
    alltext=strings(b)
    assert "91.01%" in alltext and "143 reserved FY2025" in alltext
    print("558 parent blocks exact; 3 new headings and 1 captioned table; 6 chapters and 11 figures retained")

if __name__=="__main__":
    main(*sys.argv[1:])
