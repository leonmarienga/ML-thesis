"""Verify exact preservation at the Pandoc block level, not just text counts."""
from collections import Counter
from json import loads
from pathlib import Path
from sys import argv

anchor_pairs = (
    ("match-the-support-of-evidence-service-and-comparison", "chapter-4-results"),
    ("what-the-reported-averages-conceal", "chapter-5-discussion-and-limitations"),
    ("preserve-the-unit-of-assessment-when-results-leave-the-model", "chapter-6-conclusion"),
    ("baselines-and-evidence-requirements-for-the-next-evaluation", "references"),
)


def nodes(v):
    if isinstance(v, dict):
        if "t" in v:
            yield v
        for item in v.values():
            yield from nodes(item)
    if isinstance(v, list):
        for item in v:
            yield from nodes(item)


def index(blocks):
    found = {}
    for i, n in enumerate(blocks):
        if n["t"] == "Header":
            attr = n["c"][1][0]
            assert attr not in found
            found[attr] = i
    return found


a,b = (loads(Path(arg).read_bytes()) for arg in argv[1:3])
assert a["meta"] == b["meta"]
starts = index(b["blocks"])
excluded = set()
for first,last in anchor_pairs:
    l,r = starts[first],starts[last]
    assert l < r
    excluded.update(range(l,r))
assert a["blocks"] == [n for i,n in enumerate(b["blocks"]) if i not in excluded]
assert sum(k.startswith("chapter-") for k in index(a["blocks"])) == 6
x,y = [Counter(n["t"] for n in nodes(doc)) for doc in (a,b)]
assert x["Image"] == y["Image"] == 11
assert y["Table"] == x["Table"]+1
assert y["Math"] == x["Math"]+5
assert any(n["t"] == "Math" and "\\sum_" in n["c"][1] for n in nodes(b))
print(f"{len(a['blocks'])} inherited top-level blocks unchanged; six chapters, {y['Image']} figures, {x['Table']}→{y['Table']} tables, {x['Math']}→{y['Math']} math nodes.")
