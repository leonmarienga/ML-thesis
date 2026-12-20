"""List changed rendered bodies, excluding folio area, and bound the edited tables."""
import json,sys,hashlib
import fitz

def page_hash(p):
 clip=fitz.Rect(0,0,p.rect.width,790)
 return hashlib.sha256(p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),clip=clip,alpha=False).samples).hexdigest()
fixed,before,after=[fitz.open(x) for x in sys.argv[1:]]
def hashes(d): return [page_hash(p) for p in d]
aa=hashes(after)
older=set(hashes(fixed))
prev=hashes(before)
same=[i for i,h in enumerate(aa,1) if h in older]
changed=[i for i,(a,b) in enumerate(zip(aa,prev),1) if a!=b]
assert len(aa)==len(prev)==108
owners={}
for label, markers in {
 "streamflow": ("Event and", "Common slots", "17,873.06", "Big Dry Creek"),
 "comparison": ("Component","Test result","Limit of the result","effectiveness result"),
}.items():
 hits=[p.number+1 for p in after[4:] if all(m.lower() in ' '.join(p.get_text().split()).lower() for m in markers)]
 assert len(hits)==1,(label,hits)
 owners[label]=hits[0]
print(json.dumps({"exact_page_body_matches_to_104":same,"changed_body_pages_vs_unrefined_108":changed,
 "complete_edited_tables_on_pages":owners,"render_scale":1.5,"body_clip_y_max":790},indent=2))
