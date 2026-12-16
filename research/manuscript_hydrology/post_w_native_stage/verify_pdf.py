"""Verify navigational targets and inserted evidence in a candidate PDF."""
import hashlib, json, sys, unicodedata
from pathlib import Path
import fitz

pdf, manifest=map(Path,sys.argv[1:3])
data=json.loads(manifest.read_text())
d=fitz.open(pdf)
texts=[p.get_text() for p in d]
def flat(s): return ' '.join(unicodedata.normalize('NFKC',s).split())
pages={}
for title,_,_,_ in data['sections']:
    nav,=[l for l in d[1].get_links() if flat(d[1].get_textbox(l['from']))==flat(title)]
    p=nav['page']
    assert p>1 and flat(title) in flat(texts[p])
    assert sum(flat(title) in flat(text) for text in texts[2:])==1
    pages[title]=p+1
assert set(data['external_urls']) <= {l.get('uri') for p in d for l in p.get_links()}
assert all(abs(p.rect.width-595.3)<0.5 and abs(p.rect.height-841.89)<0.5 for p in d)
assert all(text.strip() for text in texts)
for i,p in enumerate(d,1):
    for x0,y0,x1,y1,*rest in p.get_text('blocks'):
        assert x0>=-1 and y0>=-1 and x1<=p.rect.width+1 and y1<=p.rect.height+1,(i,x0,y0,x1,y1)
assert 'Appendix W' in ' '.join(texts[-3:])
print(json.dumps(dict(pages=len(d),format='A4',destinations=pages,verified_external_evidence_urls=len(data['external_urls']),pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest()),indent=2))
