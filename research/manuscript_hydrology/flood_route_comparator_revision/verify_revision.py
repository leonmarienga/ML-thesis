"""Audit the whole Pandoc document tree and the local reading copy."""
import json
from html.parser import HTMLParser
from pathlib import Path
import sys

base, revised, preview = map(Path, sys.argv[1:])
doc0=json.loads(base.read_text())
doc1=json.loads(revised.read_text())
assert {k:v for k,v in doc0.items() if k!="blocks"}=={k:v for k,v in doc1.items() if k!="blocks"}
i=0
add=[]
section=None
subsection=None
for b in doc1["blocks"]:
    if b["t"]=="Header":
        level=b["c"][0]
        anchor=b["c"][1][0]
        if level<=2:
            section,subsection=anchor,None
        if level==3:
            subsection=anchor
    if i<len(doc0["blocks"]) and b==doc0["blocks"][i]:
        i+=1
    else:
        assert b["t"]=="Para",(section,subsection,b["t"])
        add.append((section,subsection,b))
assert i==len(doc0["blocks"]), "Some predecessor content did not survive"
zones=[(s,h) for s,h,_ in add]
assert zones==[
    ("ai-assisted-decision-support-framework-for-disaster-relief-resource-allocation-under-uncertainty",None),
    *([("chapter-2-literature-and-conceptual-framework","humanitarian-logistics-uncertainty-and-decision-support")]*3),
    *([("chapter-5-discussion-and-limitations","separate-failure-mechanisms-from-route-geometry-and-implementation-readiness")]*2),
    ("references",None),("references",None)
],zones

class Inspect(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=[]
        self.links=[]
        self.images=[]
        self.inline_svg=0
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])
        if tag=="a":
            self.links.append(d.get("href",""))
        if tag=="svg":
            self.inline_svg+=1
        if tag=="img":
            self.images.append(d["src"])

view=Inspect();view.feed(preview.read_text())
for doi in ("10.1007/s44212-024-00040-0","10.1007/s40710-026-00818-1"):
    assert view.links.count("https://doi.org/"+doi)==1
assert any("/394a7cdd6f55d4014061fd5e09263f508ebf63c2/" in x for x in view.links)
keyids=[f"chapter-{n}-" for n in range(1,7)]
assert all(sum(i.startswith(c) for i in view.ids)>=1 for c in keyids)
assert len(view.images)+view.inline_svg==11 and all(x.startswith("data:image/") for x in view.images)
print(f"{i} predecessor blocks retained exactly; {len(add)} new paragraphs in prescribed places.")
print("Six chapters, two DOI links and 11 embedded figures verified in standalone HTML.")
