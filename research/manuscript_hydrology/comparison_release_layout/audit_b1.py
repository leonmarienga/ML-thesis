"""Compare body renderings, requiring B1 drawing and label on the same page."""
import fitz,hashlib,json,sys
from pathlib import Path
old_path,new_path=map(Path,sys.argv[1:])
olders,news=map(fitz.open,(old_path,new_path))
def body_hash(p):
 pix=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),clip=fitz.Rect(0,0,p.rect.width,790),alpha=False)
 return hashlib.sha256(pix.samples).hexdigest()
prev=[body_hash(p) for p in olders]
now=[body_hash(p) for p in news]
for i,p in enumerate(news,1):
 assert p.get_text(clip=fitz.Rect(485,794,p.rect.width,p.rect.height)).strip()==str(i),i
a,=[p for p in news if p.search_for("Figure B1. The empirical frontier")]
b,=[p for p in news if p.search_for("Figure F6. The matrix")]
assert a.get_images() and b.get_images()
assert news[a.number-1].search_for("Appendix B Allocation frontier") or a.search_for("Appendix B Allocation frontier")
print(json.dumps({
 "new_pages":len(news),"old_pages":len(olders),
 "new_body_pages_not_matching_prior_at_same_number":[i+1 for i,x in enumerate(now) if i>=len(prev) or prev[i]!=x],
 "new_body_pages_not_matching_any_prior":[i+1 for i,x in enumerate(now) if x not in set(prev)],
 "B1_figure_and_caption_page":a.number+1,"F6_figure_and_caption_page":b.number+1,
 "pdf_sha256":hashlib.sha256(new_path.read_bytes()).hexdigest()
},indent=2))
