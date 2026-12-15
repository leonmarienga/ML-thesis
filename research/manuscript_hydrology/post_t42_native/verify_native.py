from hashlib import sha256
from pathlib import Path
import json
from zipfile import ZipFile
from lxml import etree
from pypdf import PdfReader

ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
    'm':'http://schemas.openxmlformats.org/officeDocument/2006/math',
    'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def data(doc):
    with ZipFile(doc) as z:
        assert z.testzip() is None
        return etree.fromstring(z.read('word/document.xml'))
base,new=map(data,['sealed.docx','Candidate.docx'])
oldnodes=[etree.tostring(x,method='c14n',exclusive=True) for x in base.xpath('w:body/*',namespaces=ns)]
newnodes=[etree.tostring(x,method='c14n',exclusive=True) for x in new.xpath('w:body/*',namespaces=ns)]
at=0
for item in newnodes:
    if at<len(oldnodes) and item==oldnodes[at]: at+=1
assert at==len(oldnodes),(at,len(oldnodes))
counts=lambda x:{key:len(x.xpath(path,namespaces=ns)) for key,path in [('tables','//w:tbl'),('drawings','//w:drawing'),('math','//m:oMath')]}
a,b=counts(base),counts(new)
assert b==dict(tables=a['tables']+1,drawings=a['drawings'],math=a['math']+2),(a,b)
bookmarks=new.xpath('//w:bookmarkStart/@w:name',namespaces=ns)
anchors=new.xpath('//w:hyperlink/@w:anchor',namespaces=ns)
for i in range(1,5):
    assert bookmarks.count(f'T43Section{i}')==anchors.count(f'T43Section{i}')==1
pdf=PdfReader('Candidate.pdf')
text=[p.extract_text() or '' for p in pdf.pages]
assert all(t.strip() for t in text)
lookup={}
for marker in ['3.35 Align','4.36 New evidence','5.26 What','6.6 Scope','Table T43.']:
    hits=[i+1 for i,t in enumerate(text) if marker in t]
    assert hits, marker
    lookup[marker]=hits
# The four added child links are the four GoTo annotations with the
# minimum left coordinate on the pinned contents page.
gotos=[]
for ref in pdf.pages[1].get('/Annots',[]):
    annot=ref.get_object()
    dest=annot.get('/Dest')
    if isinstance(dest,list):
        gotos.append((float(annot['/Rect'][0]),pdf.get_page_number(dest[0].get_object())+1))
min_x=min(x for x,_ in gotos)
new_dest=sorted(page for x,page in gotos if abs(x-min_x)<0.01)
assert new_dest==sorted(max(v) for k,v in lookup.items() if k!='Table T43.'),new_dest
page_count=len(text)
assert page_count>=92
print(json.dumps({'inherited_docx_blocks':at,'sealed_counts':a,'candidate_counts':b,
                  'local_pdf_pages':page_count,'marker_pages':lookup,'new_word_bookmarks':4,'verified_pdf_child_destinations':new_dest,
                  'candidate_docx_sha256':sha256(Path('Candidate.docx').read_bytes()).hexdigest(),
                  'candidate_pdf_sha256':sha256(Path('Candidate.pdf').read_bytes()).hexdigest()},indent=2,sort_keys=True))
