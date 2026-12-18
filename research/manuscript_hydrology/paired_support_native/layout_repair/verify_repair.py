from hashlib import sha256
import json, sys
from pathlib import Path
import fitz
f=Path(sys.argv[1])
d=fitz.open(f)

def located(text):
    p,=[p for p in d if p.search_for(text)]
    return p

f6=located("Figure F6. The matrix")
top,=f6.search_for("Figure F6. The matrix")
bottom,=f6.search_for("accounted for 91.81%.")
assert bottom.y0>top.y0
assert any(0<top.y0-z["bbox"][3]<60 for z in f6.get_image_info())
t4=located("Table T4. Overall absolute dollar error")
assert t4.search_for("Original frozen stack") and t4.search_for("5,131,359.54")
w_title="Appendix W Evidence admission across rainfall"
match=[]
for p in d[:4]:
    for reg in p.search_for(w_title):
        match.extend((p.number+1,l) for l in p.get_links()
                     if l["kind"]==fitz.LINK_GOTO and (l["from"] & reg).get_area()>.5*reg.get_area())
(contents,link),=match
w=d[link["page"]]
assert any(abs(r.y0-link["to"].y)<30 for r in w.search_for(w_title))
assert d[w.number+1].search_for("W.5 From units delivered to complete household service")
for p in d:
    assert p.get_text(clip=fitz.Rect(485,794,p.rect.width,p.rect.height)).strip()==str(p.number+1)
print(json.dumps(dict(pages=len(d), all_footers=True, f6_page=f6.number+1,
      t4_caption_and_first_row=t4.number+1, w_contents=contents,w_page=w.number+1,
      pdf_sha256=sha256(f.read_bytes()).hexdigest()),indent=2))
