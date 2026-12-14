"""Verify T42 internal destinations and bound the reflow from the appendix equation correction."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import math
import re
import sys
import fitz

prior, indexed = map(Path, sys.argv[1:])
def norm(s): return " ".join(s.split())
def label(s): return norm(s).replace("’", "'")
with fitz.open(prior) as a, fitz.open(indexed) as b:
    assert len(a) == len(b) == 92
    out = {label(name):(p, tuple(info["to"])) for level,name,p,info in b.get_toc(simple=False) if level==1}
    chapters = {name for name in out if re.match(r"Chapter [1-6] ",name)}
    app = {name for name in out if re.match(r"Appendix [A-V] ",name)}
    assert len(chapters)==6 and len(app)==22 and {"Abstract", "References"} <= out.keys()
    exp = {(2,name):name for name in {"Abstract","References"} | chapters | app}
    exp.update({(8,"Appendix D"):next(s for s in app if s.startswith("Appendix D ")),
                (29,"Appendix I"):next(s for s in app if s.startswith("Appendix I "))})
    found={}
    ext=Counter()
    glyph_flags=[]
    diff=[]
    for p,q in zip(a,b):
        pnum=q.number+1
        assert p.rect==q.rect
        if p.get_pixmap(dpi=132).samples!=q.get_pixmap(dpi=132).samples:
            diff.append(pnum)
        t=q.get_text()
        assert t.strip()
        if "\ufffd" in t:glyph_flags.append(pnum)
        for m in q.get_links():
            if m["kind"] == fitz.LINK_URI:
                ext[m["uri"]]+=1
            else:
                assert m["kind"]==fitz.LINK_GOTO, m
                k=(pnum,label(q.get_textbox(m["from"])))
                assert k in exp and k not in found,k
                expected=out[exp[k]]
                errors=math.dist(expected[1],tuple(m["to"]))
                assert expected[0]==m["page"]+1 and errors<=1.0,(k,expected,m)
                found[k]=[m["page"]+1, round(errors,4)]
    assert set(found)==set(exp)
    assert diff==[73,80,81,82],diff
    assert any("T42. Exact historical band matches for the workbook forest" in p.get_text().replace("\n"," ") for p in b[2:4])
    assert not glyph_flags,glyph_flags
    print(json.dumps({"pdf_sha256":sha256(indexed.read_bytes()).hexdigest(),"pages":len(b),"pixel_comparison_dpi":132,
      "only_changed_pages_after_appendix_correction":diff,"replacement_character_pages":glyph_flags,"distinct_outgoing_urls":len(ext),
      "outgoing_annotations":sum(ext.values()),"internal_links_checked":len(found),
      "internal_links":[{"from_page":p,"label":s,"destination_page":v[0],"distance_to_heading_pt":v[1]} for (p,s),v in sorted(found.items())]},
      sort_keys=True, indent=2))
