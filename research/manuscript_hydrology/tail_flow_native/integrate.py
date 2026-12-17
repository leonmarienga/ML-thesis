"""Insert eight verified Markdown subsections into the exact Post-W DOCX."""
import argparse, hashlib, json, subprocess, tempfile
from copy import deepcopy
from pathlib import Path
from lxml.etree import tostring
from docx import Document
from docx.oxml.ns import qn

ap=argparse.ArgumentParser()
for name in ('baseline','sections','output'): ap.add_argument(name,type=Path)
a=ap.parse_args()
assert hashlib.sha256(a.baseline.read_bytes()).hexdigest()=='53a0f6180b69be8199a41a90037087c0557c098c059f9b18b056ad922bac5262'
d=Document(a.baseline)
body=d.element.body
prior=[tostring(x) for x in body]
ids={int(e.get(qn('w:id'))) for e in body.iter(qn('w:bookmarkStart'))}
names={e.get(qn('w:name')) for e in body.iter(qn('w:bookmarkStart'))}
next_id=max(ids)+1
styles={s.style_id for s in d.styles}
sections=json.loads(a.sections.read_text())
inserted=set()
links=set()
math=0
placed=[]
previous={}
for i,(group,marker,section) in enumerate(sections,1):
    target,=[p for p in d.paragraphs if p.style.style_id=='Heading2' and p.text==marker.removeprefix('## ')]
    nav,=[p for p in d.paragraphs if p._p.xpath(f'./w:hyperlink[@w:anchor="{previous.get(group,f"PostWSection{group}")}"]')]
    title=section.splitlines()[0].removeprefix('### ')
    anchor=f'TailFlowSection{i}'
    previous[group]=anchor
    assert anchor not in names
    names.add(anchor)
    with tempfile.TemporaryDirectory() as td:
        frag=Path(td)/'fragment.docx'
        subprocess.run(['pandoc','-f','markdown','-t','docx','-o',str(frag)],input=section.encode(),check=True)
        f=Document(frag)
    elements=f.element.body[:-1]
    start,*elements,end=elements
    assert start.tag==qn("w:bookmarkStart") and end.tag==qn("w:bookmarkEnd")
    elements[0].insert(1,start)
    elements[0].append(end)
    assert elements and elements[0].find("./"+qn("w:pPr")+"/"+qn("w:pStyle")).get(qn("w:val"))=="Heading3"
    seen=[]
    for child in elements:
        c=deepcopy(child)
        for e in c.iter():
            if e.tag==qn('w:bookmarkStart'):
                assert not seen
                seen.append(e.get(qn('w:id')))
                e.set(qn('w:id'),str(next_id))
                e.set(qn('w:name'),anchor)
            if e.tag==qn('w:bookmarkEnd'):
                assert seen==[e.get(qn('w:id'))]
                e.set(qn('w:id'),str(next_id))
            if e.tag in (qn('w:pStyle'),qn('w:rStyle')): assert e.get(qn('w:val')) in styles
            if e.tag==qn('m:oMath'): math+=1
            for q in ('r:id','r:embed','r:link'):
                attr=qn(q)
                if attr not in e.attrib: continue
                rel=f.part.rels[e.get(attr)]
                assert q=='r:id' and rel.is_external and rel.reltype.endswith('/hyperlink')
                assert rel.target_ref.startswith('https://github.com/leonmarienga/ML-thesis/blob/')
                links.add(rel.target_ref)
                e.set(attr,d.part.relate_to(rel.target_ref,rel.reltype,is_external=True))
        target._p.addprevious(c)
        inserted.add(c)
    assert len(seen)==1
    next_id+=1
    line=deepcopy(nav._p)
    hyperlink,=line.xpath('./w:hyperlink')
    hyperlink.set(qn('w:anchor'),anchor)
    label,=hyperlink.xpath('.//w:t')
    label.text=title
    nav._p.addnext(line)
    inserted.add(line)
    placed.append((title,anchor,marker.removeprefix('## '),len(elements)))
assert len(placed)==8 and len(links)==11
new_positions={i for i,c in enumerate(body) if c in inserted}
d.save(a.output)
out=Document(a.output)
assert [tostring(c) for i,c in enumerate(out.element.body) if i not in new_positions]==prior
assert len(out.tables)==len(d.tables)
assert len(out.tables)==len(Document(a.baseline).tables)+1
for j,(title,anchor,target,count) in enumerate(placed):
    h,=[p for p in out.paragraphs if p.style.style_id=='Heading3' and p.text==title]
    assert h._p.xpath(f'./w:bookmarkStart[@w:name="{anchor}"]')
    n,=[p for p in out.paragraphs if p._p.xpath(f'./w:hyperlink[@w:anchor="{anchor}"]')]
    assert n.text==title
    index=out.element.body.index(h._p)
    b=out.element.body[index+count]
    next_title=placed[j+1][0] if j+1<len(placed) and placed[j+1][2]==target else target
    assert ''.join(b.xpath('.//w:t/text()'))==next_title
print(json.dumps(dict(original_nodes=len(prior),added_nodes=len(inserted),native_equations=math,external_urls=sorted(links),sections=placed,docx_sha256=hashlib.sha256(a.output.read_bytes()).hexdigest()),indent=2))
