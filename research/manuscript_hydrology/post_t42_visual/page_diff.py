from pathlib import Path
from hashlib import sha256
from collections import Counter
import json
import fitz
base=fitz.open('sealed.pdf'); new=fitz.open('Candidate.pdf')
assert sha256(Path('sealed.pdf').read_bytes()).hexdigest()=='37d5e6024553f7089a074e487d1f225c061491e240ac4afe8d4b6016dfe79175'
assert sha256(Path('Candidate.pdf').read_bytes()).hexdigest()=='66fb14d28e0b880930aa40a3db9f90bee9566da7b899e87e5fc46f7f061c544d'
assert (len(base),len(new))==(92,95)
def raster(doc):
    docs=[]
    for i,p in enumerate(doc):
        assert p.rect.height>840
        footer=p.get_textbox(fitz.Rect(0,790,p.rect.width,p.rect.height)).strip()
        assert not footer or footer==str(i+1),(i+1,footer)
        assert not any(w[1]<790<w[3] for w in p.get_text('words'))
        data=p.get_pixmap(matrix=fitz.Matrix(2,2),colorspace=fitz.csRGB,alpha=False,clip=fitz.Rect(0,0,p.rect.width,790))
        docs.append(sha256(data.samples).hexdigest())
    return docs
old,updated=raster(base),raster(new)
oldN,newN=Counter(old),Counter(updated)
mapping={i+1:old.index(x)+1 for i,x in enumerate(updated) if oldN[x]==newN[x]==1}
unmatched=[i+1 for i in range(len(new)) if i+1 not in mapping]
assert list(mapping.values())==sorted(mapping.values())
for j in unmatched:
    new[j-1].get_pixmap(matrix=fitz.Matrix(1.65,1.65)).save(f'visual/changed-{j:02d}.png')
print(json.dumps({'exact_body_raster_matches':len(mapping),'same_body_new_to_sealed':mapping,'changed_candidate_pages':unmatched,
                  'footer_only_crop_after_y_pt':790,'raster_dpi':144,'candidate_pages':len(new)},indent=2))
