"""Build an editable six-band revision from pinned T33 and T42 sources."""
import copy
import hashlib
from pathlib import Path
import re
import subprocess
from zipfile import ZipFile
from lxml import etree

W="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
P="http://schemas.openxmlformats.org/package/2006/relationships"
M="http://schemas.openxmlformats.org/officeDocument/2006/math"
NS=dict(w=W,r=R,m=M)
A=W.join(("{","}"))
Q=lambda x:A+x
RID="{"+R+"}id"
DOCP="word/document.xml"
RELP="word/_rels/document.xml.rels"
PARENT="2b8b72e7a475277bfa9977061e8a2c93eeb3f43758b5b78034959d07d2e0ab24"
SOURCE="fb1ff81d98faa02d0b5ae0193823062a1725c835b51f4a63fe16bbcb5c0ae474"
NEXT_ID="Record identity and measurement range revision"

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def xml(z,name):
    return etree.fromstring(z.read(name))

def ptext(x):
    return "".join(x.xpath(".//w:t/text()",namespaces=NS))

def pstyle(x):
    return x.xpath("./w:pPr/w:pStyle/@w:val",namespaces=NS)

def put(node,name,**attrs):
    n=etree.SubElement(node,Q(name))
    for key,val in attrs.items():
        n.set(Q(key),str(val))
    return n

def clear(node,names):
    for child in list(node):
        if child.tag in {Q(x) for x in names}: node.remove(child)

def table_layout(tb):
    widths=(3220,2090,2200,1807)
    pr=tb.find(Q("tblPr"))
    clear(pr,["tblStyle","tblW","tblLayout"])
    pr.insert(0,etree.Element(Q("tblStyle"),{Q("val"):"Table"}))
    pr.insert(1,etree.Element(Q("tblW"),{Q("w"):"5000",Q("type"):"pct"}))
    pr.insert(2,etree.Element(Q("tblLayout"),{Q("type"):"fixed"}))
    grid=tb.find(Q("tblGrid"))
    for j,col in enumerate(grid):col.set(Q("w"),str(widths[j]))
    for i,tr in enumerate(tb.findall(Q("tr"))):
        trpr=tr.find(Q("trPr"))
        if trpr is None:
            trpr=etree.Element(Q("trPr"));tr.insert(0,trpr)
        if trpr.find(Q("cantSplit")) is None:put(trpr,"cantSplit")
        if i==0 and trpr.find(Q("tblHeader")) is None:put(trpr,"tblHeader",val="on")
        for j,td in enumerate(tr.findall(Q("tc"))):
            tcp=td.find(Q("tcPr"))
            clear(tcp,["tcW"]);put(tcp,"tcW",w=widths[j],type="dxa")
            for para in td.findall(Q("p")):
                pp=para.find(Q("pPr"))
                if pp is None:
                    pp=etree.Element(Q("pPr"));para.insert(0,pp)
                clear(pp,["pStyle","keepNext","spacing","jc"])
                put(pp,"pStyle",val="Compact")
                if i < len(tb.findall(Q("tr")))-1: put(pp,"keepNext")
                put(pp,"spacing",before=0,after=40,line=240,lineRule="auto")
                put(pp,"jc",val="left")


import difflib
import sys

parent, old, new, work, output = map(Path, sys.argv[1:])
assert digest(parent) == "69c0cfdcbf8916b19f1808f7ee34417d944600581dd5c78204d38091c509f893"
assert digest(old) == SOURCE
assert digest(new) == "70a60e7231c897ef5e6d19070128bdd92d1b6158e1634a9235c82591c3e39c38"
a,b = [x.read_text().splitlines() for x in (old,new)]
work.mkdir(parents=True,exist_ok=True)
with ZipFile(parent) as z:
    root,rels=xml(z,DOCP),xml(z,RELP)
    body=root.find(Q("body"))
    originals=list(body)
    styles=set(xml(z,"word/styles.xml").xpath(".//w:style/@w:styleId",namespaces=NS))
    targets={r.get("Target"):r.get("Id") for r in rels if r.get("TargetMode")=="External"}
    all_ids={r.get("Id") for r in rels}
    inserts=0
    for tag,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if tag=="equal":continue
        assert tag=="insert"
        seek=next(x.strip() for x in a[i:] if x.strip())
        query=re.sub(r"^#+ ","",seek)[:65]
        possible=[p for p in originals if p.tag==Q("p") and ptext(p).startswith(query)]
        if seek.startswith("## "):possible=[p for p in possible if pstyle(p)==["Heading2"]]
        assert len(possible)==1,(seek,len(possible))
        anchor=possible[0]
        md=work/f"{i}.md"; fragment=md.with_suffix(".docx")
        fragment_md="\n".join(b[k:l]).strip()+"\n"
        # This one sourced paragraph uses dollar-delimited TeX. Preserve every
        # expression while adapting only those delimiters to the pinned dialect.
        if "defines a single surface-depth state" in fragment_md:
            lines=fragment_md.splitlines(keepends=True)
            matches=[i for i,line in enumerate(lines) if "defines a single surface-depth state" in line]
            assert len(matches)==1
            i=matches[0]
            lines[i],converted=re.subn(r"\$([^$\n]+)\$", lambda m:r"\("+m[1]+r"\)",lines[i])
            assert converted==8
            fragment_md="".join(lines)
        md.write_text(fragment_md)
        cmd=["pandoc","-f","markdown-tex_math_dollars+tex_math_single_backslash+gfm_auto_identifiers-implicit_figures","--reference-doc",str(parent),str(md),"-o",str(fragment)]
        proc=subprocess.run(cmd,check=True,capture_output=True)
        assert not proc.stderr,proc.stderr
        with ZipFile(fragment) as zz:
            fr=xml(zz,DOCP).find(Q("body"))
            frrels={r.get("Id"):r for r in xml(zz,RELP)}
            for n in list(fr):
                if n.tag==Q("sectPr"):continue
                for mark in n.xpath(".//w:bookmarkStart|.//w:bookmarkEnd",namespaces=NS):mark.getparent().remove(mark)
                assert not n.xpath(".//w:numPr|.//w:sectPr|.//*[@r:embed]",namespaces=NS)
                for h in n.xpath(".//w:hyperlink",namespaces=NS):
                    r=frrels[h.get(RID)]
                    target=r.get("Target")
                    assert r.get("TargetMode")=="External" and target.startswith("https://"),target
                    if target not in targets:
                        rid=next(f"rId{i}" for i in range(1,10000) if f"rId{i}" not in all_ids)
                        r.set("Id",rid);rels.append(r);all_ids.add(rid);targets[target]=rid
                    h.set(RID,targets[target])
                if n.tag==Q("tbl"):
                    assert len(n.find(Q("tblGrid")))==4
                    table_layout(n)
                if n.tag==Q("p") and ptext(n).startswith("Table T42."):
                    pr=n.find(Q("pPr"))
                    if pr is None:
                        pr=etree.Element(Q("pPr"));n.insert(0,pr)
                    clear(pr,["keepNext"]);put(pr,"keepNext")
                assert set(n.xpath(".//w:pStyle/@w:val|.//w:rStyle/@w:val|.//w:tblStyle/@w:val",namespaces=NS))<=styles
                anchor.addprevious(n);inserts+=1
    assert [n for n in body if n in set(originals)]==originals
    assert inserts>50
    cover=[n for n in originals[1].xpath(".//w:t",namespaces=NS) if NEXT_ID in n.text]
    assert len(cover)==1
    previous="Record identity and measurement range revision, 11 December 2026 (supervisor-review proof; not formal submission)"
    current="Six-band analysis revision, 14 December 2026 (working Word proof; not formal submission)"
    assert previous in cover[0].text
    cover[0].text=cover[0].text.replace(previous,current)
    notice=originals[2].xpath(".//w:t",namespaces=NS)
    assert len(notice)==1 and notice[0].text.startswith("11 December 2026 review proof:")
    notice[0].text="This working manuscript incorporates the six-band historical results and subsequent evidence updates. It does not replace the sealed 84-page supervisor-review package and does not constitute a formal university submission."
    index_rows=[n for n in originals if n.tag==Q("p") and not pstyle(n)==["TableCaption"] and len(n.xpath(".//w:t",namespaces=NS))==2 and ptext(n).startswith("T33. Record identity,")]
    assert len(index_rows)==1
    row=copy.deepcopy(index_rows[0])
    vals=row.xpath(".//w:t",namespaces=NS)
    assert len(vals)==2 and vals[0].text=="T33."
    vals[0].text="T42."
    vals[1].text=" Exact historical band matches for the workbook forest"
    index_rows[0].addnext(row)
    figures=[n for n in originals if n.tag==Q("p") and ptext(n).startswith("Figure F8.")]
    assert len(figures)==1
    caption=figures[0]
    figure=caption.getprevious()
    assert figure.xpath(".//w:drawing",namespaces=NS)
    prior=figure.find(Q("pPr"))
    assert prior.find(Q("keepNext")) is None
    assert caption.find(Q("pPr")).find(Q("keepNext")) is not None
    put(prior,"keepNext")
    clear(caption.find(Q("pPr")),["keepNext"])
    newxml={DOCP:root,RELP:rels}
    with ZipFile(output,"x") as out:
        for entry in z.infolist():
            content=etree.tostring(newxml[entry.filename],encoding="UTF-8",xml_declaration=True,standalone=True) if entry.filename in newxml else z.read(entry)
            out.writestr(entry,content)
    print("Preserved inherited blocks:",len(originals), "New blocks:",inserts+1)
