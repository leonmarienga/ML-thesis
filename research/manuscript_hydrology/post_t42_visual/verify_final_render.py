"""Compare final visual candidate with the inspected rendering before a TOC indent-only repair."""
from pathlib import Path
from hashlib import sha256
import json
import fitz

before=fitz.open('Before_Nav_Fix.pdf')
assert sha256(Path('Before_Nav_Fix.pdf').read_bytes()).hexdigest()=='66fb14d28e0b880930aa40a3db9f90bee9566da7b899e87e5fc46f7f061c544d'
after=fitz.open('Candidate.pdf')
assert len(before)==len(after)==95
pixels=lambda p,box:sha256(p.get_pixmap(matrix=fitz.Matrix(2,2),clip=box).samples).hexdigest()
changed=[i+1 for i,(a,b) in enumerate(zip(before,after,strict=True)) if pixels(a,a.rect)!=pixels(b,b.rect)]
assert changed==[2],changed
on=after[1]
labels=['3.35 Align','4.36 New evidence','5.26 What','6.6 Scope']
contents=['Chapter 3 Methodology','Chapter 4 Results','Chapter 5 Discussion and limitations','Chapter 6 Conclusion']
dests={}
for label,parent in zip(labels,contents,strict=True):
  child=on.search_for(label)
  anchor=on.search_for(parent)
  assert len(child)==len(anchor)==1
  assert child[0].x0>anchor[0].x0+6
  links=[v for v in on.get_links() if (v['from'] & child[0]).get_area() > 1]
  assert len(links)==1 and links[0]['page']>=0
  pg=links[0]['page']
  assert label in after[pg].get_text()
  dests[label]=pg+1
page_map={row[1]:row[2] for row in after.get_toc() if row[1].startswith(('Chapter ','Appendix ','References'))}
new_sha=sha256(Path('Candidate.pdf').read_bytes()).hexdigest()
print(json.dumps({'pdf_sha256':new_sha,'changed_after_indent_repair':changed,
                  'full_page_raster_matches_to_reviewed_intermediate':94,'locators':page_map,'verified_child_links':dests},
                 indent=2,sort_keys=True))
on.get_pixmap(matrix=fitz.Matrix(1.8,1.8)).save('visual/final-toc.png')
