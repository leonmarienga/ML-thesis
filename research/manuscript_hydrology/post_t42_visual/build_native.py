"""Add the scoped post-T42 source sections to the exact sealed Word baseline."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.text.paragraph import Paragraph
from docx.shared import Inches

base,source,out=map(Path,sys.argv[1:])
assert sha256(base.read_bytes()).hexdigest()=='4899f1ee28f3d9b38202a0df05bb79c788acfdf14349f9e6c9bd5d1e69fbff00'
assert sha256(source.read_bytes()).hexdigest()=='5e387c57d3bc63ec363287fc5fff1a654a1d0e1179ae6788a4c40ea81abaf43a'
md=source.read_text()
assert not out.exists()
doc=Document(base)
mapping={
    '3.35':('Chapter 3 Methodology','Chapter 4 Results'),
    '4.36':('Chapter 4 Results','Chapter 5 Discussion and limitations'),
    '5.26':('Chapter 5 Discussion and limitations','Chapter 6 Conclusion'),
    '6.6':('Chapter 6 Conclusion','References'),
}
maxid=max(int(x.get(qn('w:id'))) for x in doc.element.iter(qn('w:bookmarkStart')))
def bookmark(node,id,name):
    opening=OxmlElement('w:bookmarkStart'); closing=OxmlElement('w:bookmarkEnd')
    opening.set(qn('w:id'),str(id)); opening.set(qn('w:name'),name)
    closing.set(qn('w:id'),str(id))
    node.insert(1 if node.find(qn('w:pPr')) is not None else 0,opening)
    node.append(closing)
def link_after(para,text,target):
    elem=OxmlElement('w:p')
    para._p.addnext(elem)
    p=Paragraph(elem,para._parent)
    p.paragraph_format.left_indent=Inches(.62)
    a=OxmlElement('w:hyperlink'); a.set(qn('w:anchor'),target)
    run=OxmlElement('w:r')
    props=OxmlElement('w:rPr')
    st=OxmlElement('w:rStyle'); st.set(qn('w:val'),'Hyperlink')
    props.append(st); run.append(props)
    wt=OxmlElement('w:t'); wt.text=text
    run.append(wt); a.append(run); elem.append(a)

style_ids={s.style_id for s in doc.styles}
with TemporaryDirectory() as tmp:
    path=Path(tmp)
    for offset,(prefix,(parent,target)) in enumerate(mapping.items(),1):
        block=re.search(rf'^### {re.escape(prefix)} [^\n]+\n.*?(?=^## )',md,re.M|re.S).group(0)
        title=block.splitlines()[0][4:]
        fragment=path/'fragment.md'; fragment.write_text(block)
        fr_doc=path/'fragment.docx'
        subprocess.run(['pandoc','--from=markdown','--to=docx',f'--reference-doc={base.resolve()}',str(fragment),'-o',str(fr_doc)],check=True)
        fr=Document(fr_doc)
        anchor,=[p for p in doc.paragraphs if p.text==target and p.style.name=='Heading 2']
        toc,=[p for p in doc.paragraphs if p.text==parent and p.style.name=='Normal']
        nodes=[deepcopy(n) for n in fr.element.body if n.tag not in {qn('w:sectPr'),qn('w:bookmarkStart'),qn('w:bookmarkEnd')}]
        assert nodes[0].tag==qn('w:p')
        for node in nodes:
            for q in list(node.iter()):
                if q.tag in {qn('w:bookmarkStart'),qn('w:bookmarkEnd')}:
                    q.getparent().remove(q)
                    continue
                for a in [x for x in q.attrib if x.startswith('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}')]:
                    assert q.tag==qn('w:hyperlink') and a==qn('r:id')
                    rel=fr.part.rels[q.get(a)]
                    assert rel.reltype==RT.HYPERLINK and rel.is_external and rel.target_ref.startswith('https://github.com/leonmarienga/ML-thesis/')
                    q.set(a,doc.part.relate_to(rel.target_ref,RT.HYPERLINK,is_external=True))
                if q.tag in {qn('w:pStyle'),qn('w:rStyle'),qn('w:tblStyle')}:
                    assert q.get(qn('w:val')) in style_ids
                assert q.tag not in {qn('w:numId'),qn('w:drawing')}
            if node.tag==qn('w:tbl'):
                for i,row in enumerate(node.findall(qn('w:tr'))):
                    pr=row.find(qn('w:trPr'))
                    if pr is None:
                        pr=OxmlElement('w:trPr')
                        row.insert(0,pr)
                    pr.append(OxmlElement('w:cantSplit'))
                    if i==0 and pr.find(qn('w:tblHeader')) is None:
                        pr.append(OxmlElement('w:tblHeader'))
            anchor._p.addprevious(node)
        name='T43Section'+str(offset)
        bookmark(nodes[0],maxid+offset,name)
        link_after(toc,title,name)

t42,=[p for p in doc.paragraphs if p.text=='T42. Exact historical band matches for the workbook forest']
new=deepcopy(t42._p); t42._p.addnext(new)
p=Paragraph(new,t42._parent)
texts=list(new.iter(qn('w:t')))
assert len(texts)==2, [t.text for t in texts]
texts[0].text='T43.'
texts[1].text=' Selected source-admission and model stress-test results'
p.paragraph_format.keep_with_next=False
doc.core_properties.title='AI-Assisted Decision-Support Framework for Disaster Relief Resource Allocation Under Uncertainty'
doc.core_properties.subject='Post-T42 review candidate; not an approved submission'
doc.save(out)
