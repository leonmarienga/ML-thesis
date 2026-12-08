"""Independently verify editable structures, new table, and PDF navigation."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile
import fitz
from lxml import etree as E
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
P="{http://schemas.openxmlformats.org/package/2006/relationships}"
M="{http://schemas.openxmlformats.org/officeDocument/2006/math}"
DOC="Thesis_Evidence_Thresholds_Revision"
PRE="Thesis_Reference_Sensitivity_And_Durable_Review"

def need(p,m):
    if not p:
        raise ValueError(m)

def sha(b): return sha256(b).hexdigest()
def text(n): return "".join(k.text or "" for k in n.iter(W+"t"))
def normalize(t): return " ".join(t.split()).translate(str.maketrans({"’":"'","‘":"'","“":'"',"”":'"'}))
def read_docx(p):
    with ZipFile(p) as z:
        root=E.fromstring(z.read("word/document.xml"))
        relationships=E.fromstring(z.read("word/_rels/document.xml.rels"))
        media=Counter(sha(z.read(n)) for n in z.namelist() if n.startswith("word/media/"))
    return root,{x.get("Target") for x in relationships.iter(P+"Relationship") if x.get("TargetMode")=="External"},media

def cells(t):
    return [[normalize(text(c)) for c in r.findall(W+"tc")] for r in t.findall(W+"tr")]

def main(out,base,inserts):
    word,pdf=out/(DOC+".docx"),out/(DOC+".pdf")
    old_word,old_pdf=base/(PRE+".docx"),base/(PRE+".pdf")
    need(sha(old_word.read_bytes())=="9f99821c374039e73bb5afcb8d8e151ab8c70d0d705a3fc48c5ab19813983d52","Parent Word bytes changed")
    need(sha(old_pdf.read_bytes())=="df9aebe23ff7e8b1944dc7e2c391557ba1710d04ca0fc7fe3e9dd90b436939a4","Parent PDF bytes changed")
    old,ol,om=read_docx(old_word); now,nl,nm=read_docx(word)
    need(om==nm and sum(nm.values())==11,"Embedded figures changed")
    num=lambda doc:[E.tostring(x,method="c14n",exclusive=True) for x in doc.iter(M+"oMath")]
    need(num(old)==num(now) and len(num(now))==132,"Editable math changed")
    version=re.compile(r"(?:Evidence thresholds revision|Reference sensitivity and durable review revision), 8 December 2026")
    def paragraphs(root):
        return [version.sub("[edition label]",text(n)) for n in root.iter(W+"p")]
    a,b=paragraphs(old),paragraphs(now); pos=0; extras=[]
    for line in b:
        if pos<len(a) and line==a[pos]:
            pos+=1
        else:
            extras.append(normalize(line))
    need(pos==len(a)==1556,"Inherited Word paragraph sequence changed")
    source=re.sub(r"(?m)^@@ [^\n]+\n","",inserts.read_text(encoding="utf-8"))
    expected={u for u in re.findall(r'\((https://github\.com/[^)]+)\)',source)}
    refs={"https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html",
          "https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_06-32_Mar06.pdf"}
    need(len(expected)==6 and ol.issubset(nl) and nl-ol==expected|refs,"Citations/doc relationships changed")
    plain=subprocess.run(["pandoc","-f","markdown","-t","plain","--wrap=none"],input=re.sub(r"(?m)^\|[^\n]*$", "", source),text=True,
                         capture_output=True,check=True).stdout
    for para in [normalize(p) for p in plain.split("\n\n") if p.strip()]:
        if para.startswith("Proxy and deployed severe share"):
            continue
        if para.startswith("- T24."):
            para=para[2:]
        if para.startswith("3.22 ") or para.startswith("4.22 ") or para.startswith("5.15 "):
            para=para.split("  ")[0]
        need(para in extras,f"New narrative omitted from editable proof: {para[:80]}")
    nav=Counter(n.get(W+"anchor") for n in now.iter(W+"hyperlink") if n.get(W+"anchor"))
    bookmarks={x.get(W+"name"):x.getparent() for x in now.iter(W+"bookmarkStart")}
    need(len(nav)==30 and sum(nav.values())==32 and all(bookmarks[k].find(W+"pPr/"+W+"pStyle").get(W+"val")=="Heading2" for k in nav),"Internal Word targets")
    parent_tables=[cells(t) for t in old.iter(W+"tbl")]; tables=[cells(t) for t in now.iter(W+"tbl")]
    newtables=[x for x in tables if x[0][0]=="Proxy and deployed severe share"]
    need(len(tables)==35 and len(newtables)==1 and [t for t in tables if t not in newtables]==parent_tables,"Inherited tables altered")
    need(newtables[0]==[
      ["Proxy and deployed severe share","Pooled overall","Pooled severe","Stratified overall","Stratified severe"],
      ["Accurate, 10%","98.00%","80.00%","90.00%","90.00%"],
      ["Accurate, 50%","90.00%","80.00%","90.00%","90.00%"],
      ["Noisy, 10%","96.13%","61.81%","90.00%","72.09%"],
      ["Same noisy proxy, 50%","80.87%","61.81%","82.04%","72.09%"],
      ["Degraded proxy, 50%","80.87%","61.81%","70.15%","48.32%"],
    ],"New editable table content mismatch")

    d=fitz.open(pdf)
    need(len(d)==69 and all(abs(p.rect.width-595.304)<.05 and abs(p.rect.height-841.89)<.05 for p in d),"A4 proof shape")
    ptext=[normalize(p.get_text()) for p in d]
    need(min(map(len,ptext))>150,"Unexpected blank or near-blank page")
    outline={t:p for _,t,p in d.get_toc()}
    need(sum(t.startswith("Chapter ") for t in outline)==6,"Chapter outline")
    marks={m: [i+1 for i,x in enumerate(ptext) if m in x] for m in (
        "3.22 Observation identity, calibration support and useful delivery",
        "4.22 Source identity, uncertainty and commodity-specific service",
        "5.15 Evidence requirements for guarantees and fallbacks",
        "Table T24. Exact fictional upper-bound coverage",
        "Evidence thresholds revision, 8 December 2026",
        "91.01%","143 reserved FY2025","4,888 archived predictions","47,253 plan")}
    need(all(marks.values()) and all(len(v)==1 for k,v in marks.items() if k not in ("91.01%","143 reserved FY2025")),"New or protected PDF wording missing")
    table_page=ptext[marks["Table T24. Exact fictional upper-bound coverage"][0]-1]
    need(all(x in table_page for row in newtables[0][1:] for x in row),"Table caption or cells split across pages")
    urls={u:[] for u in expected|refs}; goto=[]
    for page in d:
        for l in page.get_links():
            if l.get("uri") in urls: urls[l["uri"]].append(page.number+1)
            if l.get("kind")==fitz.LINK_GOTO: goto.append(l.get("page"))
    need(all(urls.values()) and len(goto)==32 and all(type(p) is int and 0<=p<len(d) for p in goto),"Proof links unresolved")
    print(json.dumps({"word_sha256":sha(word.read_bytes()),"pdf_sha256":sha(pdf.read_bytes()),
                      "pdf_pages_a4":len(d),"word_native_math_objects":len(num(now)),"word_tables":len(tables),
                      "word_figure_payloads":sum(nm.values()),"word_inherited_paragraphs_preserved":pos,
                      "added_word_paragraphs_and_cells":len(extras),"word_and_pdf_internal_links":len(goto),
                      "new_link_pages":urls,"new_or_protected_text_pages":marks,
                      "appendix_v_page":next(p for t,p in outline.items() if t.startswith("Appendix V")),
                      "references_page":outline["References"],"chapters":6,"new_table_data_cells":20},sort_keys=True,indent=2))

if __name__=="__main__":main(*map(Path,sys.argv[1:]))
