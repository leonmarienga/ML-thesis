"""Apply only the pinned T32/T33 Markdown additions to the sealed T31 Word proof."""
import argparse
import copy
from csv import DictReader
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
HEADS={"abstract":"Abstract","introduction":"Chapter 1 Introduction","results":"Chapter 4 Results",
       "discussion":"Chapter 5 Discussion and limitations","conclusion":"Chapter 6 Conclusion","references":"References"}
BASE_ID="Evidence support and oversight revision"
NEXT_ID="Record identity and measurement range revision"

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def xml(z,name):
    return etree.fromstring(z.read(name))

def ptext(x):
    return "".join(x.xpath(".//w:t/text()",namespaces=NS))

def pstyle(x):
    return x.xpath("./w:pPr/w:pStyle/@w:val",namespaces=NS)

def chunks(directory):
    s=(directory/"insertions.md").read_text()
    with (directory/"EVIDENCE.tsv").open() as f:
        urls={v["key"]:'https://github.com/leonmarienga/ML-thesis/blob/'+v["commit"]+"/"+v["path"] for v in DictReader(f,delimiter="\t")}
    parts=re.split(r"^@@ ([a-z]+)\n",s,flags=re.M)
    return {k:re.sub(r"\{\{([a-z]+)\}\}",lambda m:urls[m[1]],s).strip() for k,s in zip(parts[1::2],parts[2::2])}

def put(node,name,**attrs):
    n=etree.SubElement(node,Q(name))
    for key,val in attrs.items():
        n.set(Q(key),str(val))
    return n

def clear(node,names):
    for child in list(node):
        if child.tag in {Q(x) for x in names}: node.remove(child)

def table_layout(tb):
    widths=(1815,4140,3362)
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

def main(argv=None):
    pa=argparse.ArgumentParser()
    for n in ("parent","source","t32_recipe","t33_recipe","work","output"):
        pa.add_argument(n,type=Path)
    o=pa.parse_args(argv)
    if digest(o.parent)!=PARENT or digest(o.source)!=SOURCE:
        raise SystemExit("Wrong parent document or source")
    a,b=chunks(o.t32_recipe),chunks(o.t33_recipe)
    new={"abstract":a["abstract"],"introduction":a["introduction"]+"\n\n"+b["index"],
         "results":a["results"]+"\n\n"+b["methods"],
         "discussion":a["discussion"]+"\n\n"+b["results"],
         "conclusion":a["conclusion"]+"\n\n"+b["discussion"],
         "references":a["references"]+"\n\n"+b["conclusion"]}
    source=o.source.read_text()
    for v in new.values():
        for section in v.split("\n\n"):
            if section and section not in source:
                raise SystemExit("Unpinned insertion not identical to source")
    with ZipFile(o.parent) as z:
        root=xml(z,DOCP);rels=xml(z,RELP)
        body=root.find(Q("body"))
        anchors={}
        for k,v in HEADS.items():
            found=[p for p in body if p.tag==Q("p") and pstyle(p)==["Heading2"] and ptext(p)==v]
            assert len(found)==1,(k,len(found))
            anchors[k]=found[0]
        prior_heading=next(p for p in body if p.tag==Q("p") and ptext(p).startswith("T31. Evidence-support and") and not pstyle(p)==["TableCaption"])
        style_ids=set(xml(z,"word/styles.xml").xpath(".//w:style/@w:styleId",namespaces=NS))
        cover=[x for x in body[1].xpath(".//w:t",namespaces=NS) if BASE_ID in x.text]
        assert len(cover)==1
        cover[0].text=cover[0].text.replace(BASE_ID,NEXT_ID)
        allocated={r.get("Id") for r in rels}
        seen_targets={r.get("Target"):r.get("Id") for r in rels if r.get("TargetMode")=="External"}
        i=1
        for key,value in new.items():
            if key=="introduction":
                for line in value.split("\n\n"):
                    clone=copy.deepcopy(prior_heading)
                    runs=clone.findall(Q("r"))
                    assert len(runs)>0
                    for n in runs:clone.remove(n)
                    marker,rest=re.fullmatch(r"- \*\*(T\d+\.)\*\* (.+)",line).groups()
                    r=put(clone,"r");rpr=put(r,"rPr");put(rpr,"b");put(r,"t").text=marker
                    r=put(clone,"r");t=put(r,"t");t.set("{http://www.w3.org/XML/1998/namespace}space","preserve");t.text=" "+rest
                    prior_heading.addnext(clone); prior_heading=clone
                continue
            if key=="abstract":
                # A review-proof label clarifies which package is already delivered.
                value="*11 December 2026 review proof: Record Identity and Measurement Range. This proof integrates the two source updates and does not supersede the delivered 80-page review package or constitute a formal university submission.*"
            o.work.mkdir(parents=True,exist_ok=True)
            f=o.work/(key+".md");piece=o.work/(key+".docx")
            f.write_text(value+"\n")
            subprocess.run(["pandoc","-f","markdown","--reference-doc",str(o.parent),str(f),"-o",str(piece)],check=True)
            with ZipFile(piece) as frag:
                pr={x.get("Id"):x for x in xml(frag,RELP)}
                fb=xml(frag,DOCP).find(Q("body"))
                for n in list(fb):
                    if n.tag==Q("sectPr"):continue
                    for sub in n.xpath(".//w:bookmarkStart|.//w:bookmarkEnd",namespaces=NS):
                        sub.getparent().remove(sub)
                    assert not n.xpath(".//w:numPr|.//w:sectPr",namespaces=NS)
                    for h in n.xpath(".//w:hyperlink",namespaces=NS):
                        dep=pr[h.get(RID)]
                        target=dep.get("Target")
                        assert dep.get("TargetMode")=="External" and target.startswith("https://github.com/leonmarienga/ML-thesis/blob/")
                        rid=seen_targets.get(target)
                        if not rid:
                            while "rId"+str(i) in allocated:i+=1
                            rid="rId"+str(i)
                            dep=copy.deepcopy(dep);dep.set("Id",rid)
                            rels.append(dep);allocated.add(rid);seen_targets[target]=rid
                        h.set(RID,rid)
                    assert not n.xpath(".//*[@r:embed]",namespaces=NS)
                    if n.tag==Q("tbl"):table_layout(n)
                    styles=n.xpath(".//w:pStyle/@w:val|.//w:rStyle/@w:val|.//w:tblStyle/@w:val",namespaces=NS)
                    assert set(styles)<=style_ids,(key,styles)
                    anchors[key].addprevious(n)
        replacements={DOCP:etree.tostring(root,encoding="UTF-8",xml_declaration=True,standalone=True),
                      RELP:etree.tostring(rels,encoding="UTF-8",xml_declaration=True,standalone=True)}
        with ZipFile(o.output,"x") as out:
            for entry in z.infolist():out.writestr(entry,replacements.get(entry.filename,z.read(entry)))

if __name__=="__main__":
    main()
