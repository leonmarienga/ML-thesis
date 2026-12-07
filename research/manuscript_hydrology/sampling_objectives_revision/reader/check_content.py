"""Compare the illustrated reader with its parent and require exact new source links."""
import json
from pathlib import Path
import re
from sys import argv
from lxml import html
old,new,ins=map(Path,argv[1:])
a,b=(html.parse(str(p)) for p in (old,new))
link=re.compile(r"\[([^]]+)\]\((https://github\.com/[^)]+)\)")
norm=lambda s:" ".join(s.split()).translate(str.maketrans({"’":"'","‘":"'"}))
raw=[q for group in ins.read_text().split("@@ ")[1:]
     for q in group.split("\n",1)[1].strip().split("\n\n")]
want=[norm(link.sub(r"\1",t)) for t in raw]
assert len(want)==9 and len(set(want))==9
p_all=lambda doc:doc.xpath("//p")
kept=[]; found=[]; sources=[]
for p in p_all(b):
    t=norm(p.text_content())
    if t not in want:
        kept.append(t)
        continue
    i=len(found)
    assert t==want[i]
    pairs=[(norm(x.text_content()),x.get("href")) for x in p.xpath(".//a")]
    assert pairs==link.findall(raw[i])
    sources.extend(pairs)
    found.append(t)
label_a="Warning clock and gauge evidence revision, 6 December 2026"
label_b="Gauge sampling and allocation objectives revision, 7 December 2026"
assert [t.replace(label_b,label_a) for t in kept]==[norm(p.text_content()) for p in p_all(a)]
assert len(found)==9 and len(sources)==5
for pattern in ("//h1|//h2|//h3","//table","//math","//img"):
    def sig(doc):
        return [(n.tag,dict(n.attrib),norm(n.text_content())) for n in doc.xpath(pattern)]
    assert sig(a)==sig(b),pattern
assert not b.xpath("//script")
print(json.dumps(dict(exact_new_paragraphs=len(found),unchanged_paragraphs=len(kept),
                      exact_pinned_external_links=len(sources),interior_structure_matches_parent=True,
                      script_free=True),indent=2,sort_keys=True))
