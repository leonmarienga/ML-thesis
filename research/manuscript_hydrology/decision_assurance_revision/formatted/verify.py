"""Independent OOXML and PDF verification for the Decision Assurance proof."""
from collections import Counter
from hashlib import sha256
import json,re,sys
from pathlib import Path
from zipfile import ZipFile
import fitz
from lxml import etree as E

W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
M="{http://schemas.openxmlformats.org/officeDocument/2006/math}"
P="{http://schemas.openxmlformats.org/package/2006/relationships}"
PROOF="Thesis_Decision_Assurance_Revision"
BASE="Thesis_Evidence_Thresholds_Revision"

def sha(x): return sha256(x).hexdigest()
def norm(s): return " ".join(s.split()).translate(str.maketrans({"“":'"',"”":'"',"’":"'","‘":"'"}))
def text(n): return "".join(k.text or "" for k in n.iter(W+"t"))
def doc(p):
    with ZipFile(p) as z:
        d=E.fromstring(z.read("word/document.xml"))
        rel=E.fromstring(z.read("word/_rels/document.xml.rels"))
        links={x.get("Target") for x in rel.iter(P+"Relationship") if x.get("TargetMode")=="External"}
        media=Counter(sha(z.read(n)) for n in z.namelist() if n.startswith("word/media/"))
        return d,links,media

def cells(t):
    return [[norm(text(c)) for c in r.findall(W+"tc")] for r in t.findall(W+"tr")]

def verify(a,b,receipts):
    dw,pdf=b/(PROOF+".docx"),b/(PROOF+".pdf")
    old,ol,om=doc(a/(BASE+".docx")); now,nl,nm=doc(dw)
    assert om==nm and sum(nm.values())==11
    math=lambda root:[E.tostring(x,method="c14n",exclusive=True) for x in root.iter(M+"oMath")]
    assert math(old)==math(now) and len(math(now))==132
    version=re.compile(r"(?:Evidence thresholds revision, 8 December 2026|Decision assurance revision, 9 December 2026)")
    ps=lambda root:[version.sub("[edition label]",text(x)) for x in root.iter(W+"p")]
    pa,pb=map(ps,(old,now))
    cursor=iter(pb)
    for i,wanted in enumerate(pa):
        assert any(x==wanted for x in cursor), (i,wanted)
    assert len(pa)>=1556
    all_tables=[cells(t) for t in now.iter(W+"tbl")]
    target=[t for t in all_tables if t[0]==["Evidence","Verified result","Interpretation limit"]]
    assert len(target)==1 and len(target[0])==9
    insertion=receipts.with_name("INSERTIONS.md").read_text()
    def strip_links(s):
        return re.sub(r"\[([^\]]+)\]\(https://[^)]+\)",r"\1",s)
    expected_rows=[[norm(strip_links(c)) for c in row.strip().strip("|").split("|")]
                   for row in insertion.splitlines() if row.startswith("|") and not row.startswith("|---")]
    assert target[0]==expected_rows, (target[0],expected_rows)
    normalized_word=set(map(norm,pb))
    prose=[norm(line) for line in insertion.splitlines() if line and
           not line.startswith(("<!--", "|", "###", "**Table"))]
    assert prose and all(line in normalized_word for line in prose)
    assert [t for t in all_tables if t not in target]==[cells(x) for x in old.iter(W+"tbl")]
    assert len(all_tables)==36
    evidence={"https://github.com/leonmarienga/ML-thesis/blob/"+h+"/"+p
              for h,p,_ in (line.split("\t") for line in receipts.read_text().splitlines()[1:])}
    assert len(evidence)==9 and nl-ol==evidence and not ol-nl
    nav=lambda d:Counter(x.get(W+"anchor") for x in d.iter(W+"hyperlink") if x.get(W+"anchor"))
    bookmarks={x.get(W+"name"):x.getparent() for x in now.iter(W+"bookmarkStart")}
    assert nav(old)==nav(now) and sum(nav(now).values())==32
    assert len(nav(now))==30 and all(bookmarks[x].find(W+"pPr/"+W+"pStyle").get(W+"val")=="Heading2" for x in nav(now))
    d=fitz.open(pdf)
    assert len(d)==70 and all(abs(p.rect.width-595.304)<.05 and abs(p.rect.height-841.89)<.05 for p in d)
    page_text=[norm(p.get_text()) for p in d]
    assert min(map(len,page_text))>150
    for p in d:
        for x0,y0,x1,y1,*_ in p.get_text("blocks"):
            assert 0<=x0<x1<=p.rect.width+0.2 and 0<=y0<y1<=p.rect.height+0.2,(p.number+1,x0,y0,x1,y1)
    outline={t:p for _,t,p in d.get_toc()}
    assert len([t for t in outline if re.match(r"Chapter [1-6]\b",t)])==6
    terms=("3.23 Versioned evidence","4.23 Additional tests","5.16 Fewer assumptions",
           "Table T25. Follow-up evidence checks","For a supervisor reviewing this successor",
           "Decision assurance revision, 9 December 2026","91.01%","143 reserved FY2025")
    marks={s:[i+1 for i,x in enumerate(page_text) if s in x] for s in terms}
    assert all(marks.values()),marks
    tp,=marks[terms[3]]
    assert all(v in page_text[tp-1] for v in ("15.340","6.264","0/30","0/9","85%","179","+3.4","−4.0")),page_text[tp-1]
    links={u:[] for u in sorted(evidence)}
    internal=[]
    for p in d:
        for l in p.get_links():
            if l.get("uri") in evidence: links[l["uri"]].append(p.number+1)
            if l.get("kind")==fitz.LINK_GOTO: internal.append(l.get("page"))
    assert len(internal)==32 and all(type(p) is int and 0<=p<len(d) for p in internal)
    assert all(p and set(p)=={tp} for p in links.values()),links
    return dict(pdf_sha256=sha(pdf.read_bytes()),word_sha256=sha(dw.read_bytes()),
         pages=len(d),a4=True,inherited_paragraphs=len(pa),math=132,figures=11,tables=36,
         internal_links=len(internal),internal_targets=len(nav(now)),t25_page=tp,t25_rows=len(target[0])-1,
         new_links=links,chapter_changes=marks,reference_page=outline["References"],
         appendix_v_page=next(p for t,p in outline.items() if t.startswith("Appendix V")))

if __name__=="__main__":
    print(json.dumps(verify(*map(Path,sys.argv[1:])),sort_keys=True,indent=2))
