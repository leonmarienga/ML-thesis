"""Check native manuscript objects, references, and round-trip PDF layout."""
from collections import Counter
from hashlib import sha256
import json,re,sys
from pathlib import Path
from zipfile import ZipFile
import fitz
from lxml import etree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
M='{http://schemas.openxmlformats.org/officeDocument/2006/math}'
P='{http://schemas.openxmlformats.org/package/2006/relationships}'
name='Thesis_Joint_Baseline_Revision'
def sha(b): return sha256(b).hexdigest()
def norm(s): return ' '.join(s.split()).translate(str.maketrans({'“':'"','”':'"','’':"'",'‘':"'"}))
def text(n): return ''.join(k.text or '' for k in n.iter(W+'t'))
def doc(p):
    with ZipFile(p) as z:
        d=E.fromstring(z.read('word/document.xml'))
        rel=E.fromstring(z.read('word/_rels/document.xml.rels'))
        links={x.get('Target') for x in rel.iter(P+'Relationship') if x.get('TargetMode')=='External'}
        media=Counter(sha(z.read(n)) for n in z.namelist() if n.startswith('word/media/'))
        return d,links,media
def cells(x):
    return [[norm(text(c)) for c in r.findall(W+'tc')] for r in x.findall(W+'tr')]
def track(seq,ref):
    pointer=iter(seq)
    for i,wanted in enumerate(ref):
        assert any(x==wanted for x in pointer),(i,wanted)
oldword,older_source,newer_source,first,second=map(Path,sys.argv[1:])
a,al,am=doc(oldword)
b,bl,bm=doc(first/(name+'.docx'))
assert am==bm and sum(bm.values())==11
version=re.compile(r'(?:Decision assurance revision|Joint baseline revision), 9 December 2026 \(supervisor-review (?:candidate|proof); not formal submission\)')
ps=lambda d:[version.sub('[edition designator]',text(x)) for x in d.iter(W+'p')]
track(ps(b),ps(a))
for item in ('T25. Follow-up evidence checks and their interpretation limits',
             'T26. Post-release evidence on clocks, censored peaks and lot routing',
             'T27. Verified baseline diagnostics'):
    assert ps(b).count(item)==1,item

nodes=lambda d:[E.tostring(x,method='c14n',exclusive=True) for x in d.iter(M+'oMath')]
na,nb=nodes(a),nodes(b)
track(nb,na)
assert len(na)==132 and len(nb)==138,(len(na),len(nb))
ta,tb=([cells(x) for x in d.iter(W+'tbl')] for d in (a,b))
assert len(ta)==36 and len(tb)==38
track(tb,ta)
def rows(p):
    src=p.read_text(); original=[line for line in src.splitlines() if line.startswith('|')]
    return [[norm(re.sub(r'\[([^\]]+)\]\(https://[^)]+\)',r'\1',c)) for c in line.strip('|').split('|')]
      for line in original if not all(re.fullmatch(r'\s*[:\-]+\s*',c) for c in line.strip('|').split('|'))]
for p in (older_source,newer_source):
    t=rows(p)
    assert len(t)==5 and len(t[0])==3 and tb.count(t)==1
evidence=set(re.findall(r'\[(?:[^\]]+)\]\((https://[^)]+)\)',older_source.read_text()+newer_source.read_text()))
evidence.add('https://doi.org/10.5281/zenodo.23383592')
assert len(evidence)==9 and bl-al==evidence and not al-bl
nav=lambda d:Counter(x.get(W+'anchor') for x in d.iter(W+'hyperlink') if x.get(W+'anchor'))
assert nav(a)==nav(b) and sum(nav(b).values())==32
marks={t:[] for t in ('3.24 Incident clocks','3.25 Baselines for changing','4.24 Real record','4.25 Baseline sensitivity',
    'lot routing (T26)','Table T27. Verified baseline diagnostics','5.17 When retrospective','5.18 What the comparator',
    'The later source checks sharpen','143 reserved FY2025','91.01%')}
links={u:set() for u in evidence}
pdf=lambda p:fitz.open(p/(name+'.pdf'))
p,q=pdf(first),pdf(second)
assert len(p)==len(q) and p.get_toc(simple=False)==q.get_toc(simple=False)
internal=[]
for i,(x,y) in enumerate(zip(p,q),1):
    assert abs(x.rect.width-595.304)<.06 and abs(x.rect.height-841.89)<.06
    assert x.get_text(sort=True)==y.get_text(sort=True) and x.get_links()==y.get_links()
    assert x.get_pixmap(alpha=False).samples==y.get_pixmap(alpha=False).samples,i
    z=norm(x.get_text())
    assert len(z)>150
    for x0,y0,x1,y1,*_ in x.get_text('blocks'):
        assert 0<=x0<x1<=x.rect.width+.2 and 0<=y0<y1<=x.rect.height+.2,i
    for k in marks:
        if k in z: marks[k].append(i)
    for l in x.get_links():
        if l.get('uri') in links: links[l['uri']].add(i)
        if l.get('kind')==fitz.LINK_GOTO: internal.append(l.get('page'))
assert all(marks.values()),marks
assert len(internal)==32 and all(type(i) is int and 0<=i<len(p) for i in internal)
outline={t:i for _,t,i in p.get_toc()}
assert sum(bool(re.match(r'Chapter [1-6]\b',t)) for t in outline)==6
for file,mark in [(older_source,'lot routing (T26)'),(newer_source,'Table T27. Verified baseline diagnostics')]:
    page,=marks[mark]
    urls=re.findall(r'\]\((https://[^)]+)\)',file.read_text())
    assert len(urls)==4 and all(links[u]=={page} for u in urls),(mark,page,links)
assert links['https://doi.org/10.5281/zenodo.23383592']
with ZipFile(first/(name+'.docx')) as x, ZipFile(second/(name+'.docx')) as y:
    assert set(x.namelist())==set(y.namelist())
    different=[n for n in x.namelist() if x.read(n)!=y.read(n)]
    assert set(different)<={'docProps/core.xml'}
    if different:
        def stable(raw):
            t=E.fromstring(raw)
            for child in list(t):
                if child.tag.endswith(('}created','}modified')):t.remove(child)
            return E.tostring(t)
        assert stable(x.read(different[0]))==stable(y.read(different[0]))
print(json.dumps(dict(pages=len(p),images=11,tables=38,native_math=138,internal=32,
    inherited_paragraphs=len(ps(a)),marks=marks,new_links={u:sorted(v) for u,v in links.items()},
    bibliography=outline['References'],appendix_v=next(i for t,i in outline.items() if t.startswith('Appendix V')),
    word_sha=sha((first/(name+'.docx')).read_bytes()),pdf_sha=sha((first/(name+'.pdf')).read_bytes()),
    compare='All page raster, text, bookmarks and links identical; Word members differ only by core date metadata if at all'),
    sort_keys=True,indent=2))
