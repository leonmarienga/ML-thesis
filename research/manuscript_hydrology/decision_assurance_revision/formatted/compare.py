"""Compare Word archive components and all PDF pages across clean builds."""
from hashlib import sha256
import json
from pathlib import Path
from zipfile import ZipFile
import fitz
from sys import argv

a,b=map(Path,argv[1:])
title="Thesis_Decision_Assurance_Revision"
def digest(p):return sha256(p.read_bytes()).hexdigest()
with ZipFile(a/(title+".docx")) as z, ZipFile(b/(title+".docx")) as y:
    assert sorted(z.namelist())==sorted(y.namelist())
    different=[n for n in z.namelist() if z.read(n)!=y.read(n)]
    assert set(different)<={"docProps/core.xml"},different
    if different:
        from lxml import etree as E
        def stable(raw):
            r=E.fromstring(raw)
            for x in list(r):
                if x.tag.endswith(("}created","}modified")): r.remove(x)
            return E.tostring(r)
        assert stable(z.read(different[0]))==stable(y.read(different[0]))
p,q=map(fitz.open,(a/(title+".pdf"),b/(title+".pdf")))
assert len(p)==len(q)==70 and p.get_toc(simple=False)==q.get_toc(simple=False)
for i,(m,n) in enumerate(zip(p,q),1):
    assert m.get_text(sort=True)==n.get_text(sort=True),i
    assert m.get_links()==n.get_links(),i
    assert m.get_pixmap(alpha=False).samples==n.get_pixmap(alpha=False).samples,i
print(json.dumps(dict(pdf_pages_equal_raster_text_links=len(p),outlines_equal=True,word_members_different=different,
    pdf_hashes=[digest(x/(title+".pdf")) for x in (a,b)],word_hashes=[digest(x/(title+".docx")) for x in (a,b)]),
    sort_keys=True,indent=2))
