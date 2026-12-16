from lxml.etree import tostring
from copy import deepcopy
from pathlib import Path
from docx import Document
from docx.oxml.ns import qn

base=Document('incoming/manuscript/Thesis_T43.docx')
add=Document('fragment.docx')
body=base.element.body
prior=[tostring(x) for x in body[:-1]]
ids={int(e.get(qn('w:id'))) for e in body.iter(qn('w:bookmarkStart'))}
names={e.get(qn('w:name')) for e in body.iter(qn('w:bookmarkStart'))}
offset=max(ids)+1
style_ids={s.style_id for s in base.styles}
used=set()
newids=set()
for child in add.element.body[:-1]:
    c=deepcopy(child)
    for e in c.iter():
        if e.tag in {qn('w:bookmarkStart'),qn('w:bookmarkEnd')}:
            x=offset+int(e.get(qn('w:id')))
            if e.tag==qn('w:bookmarkStart'):
                n=e.get(qn('w:name'))
                assert x not in ids|newids and n not in names
                newids.add(x)
                names.add(n)
            else:
                assert x in newids
            e.set(qn('w:id'),str(x))
        if e.tag in {qn('w:pStyle'),qn('w:rStyle')}:
            assert e.get(qn('w:val')) in style_ids
        for key in (qn('r:id'),qn('r:embed'),qn('r:link')):
            if key not in e.attrib: continue
            ref=add.part.rels[e.get(key)]
            assert key==qn('r:id') and ref.is_external and ref.reltype.endswith('/hyperlink')
            assert ref.target_ref.startswith('https://github.com/leonmarienga/ML-thesis/')
            used.add(ref.target_ref)
            e.set(key,base.part.relate_to(ref.target_ref,ref.reltype,is_external=True))
    if c.tag==qn('w:p') and c.xpath('.//w:pStyle[@w:val="Heading2"]'):
        pPr=c.get_or_add_pPr()
        pPr.get_or_add_pageBreakBefore()
    body.insert(len(body)-1,c)
assert len(newids)==6 and len(used)==9
base.save('Review_Candidate.docx')
d=Document('Review_Candidate.docx')
assert [tostring(x) for x in d.element.body[:len(prior)]]==prior
assert len(d.tables)==46 and any('W.5 From units' in p.text for p in d.paragraphs)
print(f'{len(prior)} original body nodes preserved, {len(newids)} unique bookmarks and {len(used)} links appended.')
