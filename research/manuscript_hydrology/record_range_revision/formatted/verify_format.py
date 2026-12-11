"""Independent native audit from unpacked Word XML and rendered PDF pages."""
import argparse
from copy import deepcopy
from difflib import SequenceMatcher
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile
from lxml import etree
import fitz

N={"w":"http://schemas.openxmlformats.org/wordprocessingml/2006/main",
   "r":"http://schemas.openxmlformats.org/officeDocument/2006/relationships",
   "m":"http://schemas.openxmlformats.org/officeDocument/2006/math"}
DP="word/document.xml"; RP="word/_rels/document.xml.rels"
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def canon(el):
    return etree.tostring(el,method="c14n",exclusive=True)
def txt(el):
    return "".join(el.xpath(".//w:t/text()",namespaces=N))
def run():
    p=argparse.ArgumentParser()
    for n in ("prior_word","word","word2","pdf","pdf2"):p.add_argument(n,type=Path)
    a=p.parse_args()
    assert sha(a.word)==sha(a.word2)
    with ZipFile(a.prior_word) as prev,ZipFile(a.word) as new:
        assert set(prev.namelist())==set(new.namelist())
        diffs=[nm for nm in prev.namelist() if prev.read(nm)!=new.read(nm)]
        assert set(diffs)=={DP,RP}
        old=etree.fromstring(prev.read(DP)); now=etree.fromstring(new.read(DP))
        ob=old.find("w:body",N); nb=now.find("w:body",N)
        ncopy=deepcopy(nb)
        cover=[t for t in ncopy[1].xpath(".//w:t",namespaces=N) if "Record identity and measurement range revision" in t.text]
        assert len(cover)==1
        cover[0].text=cover[0].text.replace("Record identity and measurement range revision","Evidence support and oversight revision")
        a0=[canon(x) for x in ob];b0=[canon(x) for x in ncopy]
        sm=SequenceMatcher(None,a0,b0,autojunk=False)
        assert all(x[0] in {"equal","insert"} for x in sm.get_opcodes())
        same=sum(j-i for t,i,j,k,l in sm.get_opcodes() if t=="equal")
        assert same==len(a0)
        forms={q:(len(old.xpath(q,namespaces=N)),len(now.xpath(q,namespaces=N))) for q in ["./w:body/w:tbl",".//m:oMath",".//w:drawing",".//w:hyperlink[@w:anchor]"]}
        assert forms["./w:body/w:tbl"]==(42,44)
        assert forms[".//w:drawing"]==(11,11)
        assert forms[".//w:hyperlink[@w:anchor]"]==(32,32)
        rs=[etree.fromstring(x.read(RP)) for x in (prev,new)]
        rel_a={r.get("Id"):dict(r.attrib) for r in rs[0]}
        rel_b={r.get("Id"):dict(r.attrib) for r in rs[1]}
        assert all(rel_b[k]==v for k,v in rel_a.items())
        links={r["Target"] for k,r in rel_b.items() if k not in rel_a}
        assert len(links)==10
        assert all(l.startswith("https://github.com/leonmarienga/ML-thesis/blob/") for l in links)
        captions=[txt(p) for p in nb if p.xpath("./w:pPr/w:pStyle[@w:val='TableCaption']",namespaces=N)]
        for n in ("T32.","T33."):assert sum(x.startswith(n) for x in captions)==1
    hit={}
    with fitz.open(a.pdf) as d,fitz.open(a.pdf2) as e:
        assert len(d)==len(e) and d.get_toc()==e.get_toc()
        reflow=len(d)
        assert len([z for z in d.get_toc() if z[1].startswith("Chapter ")])==6
        pnames={"t32":"T32. Paired funding bounds","t33":"T33. Record identity, verified receipt",
                "m32":"3.30 Compare fixed forecasts","m33":"3.31 Separate record identity",
                "d32":"5.23 Check whether the comparison","d33":"5.24 An apparent match",
                "c32":"6.4 Next tests following","c33":"6.5 Preserve a verified evidence chain"}
        for i,(p,q) in enumerate(zip(d,e,strict=True),1):
            assert abs(p.rect.width-595.3)<0.5 and abs(p.rect.height-841.9)<0.5
            assert p.get_text()==q.get_text()
            assert p.get_links()==q.get_links()
            assert p.get_pixmap(matrix=fitz.Matrix(105/72,105/72)).samples==q.get_pixmap(matrix=fitz.Matrix(105/72,105/72)).samples
            s=" ".join(p.get_text().split())
            for k,v in pnames.items():
                if v in s:hit.setdefault(k,[]).append(i)
            for r in p.get_links():
                if r.get("uri") in links:
                    hit.setdefault(r["uri"],set()).add(i)
                elif r.get("kind")==fitz.LINK_GOTO:
                    assert 0<=r["page"]<len(d)
        assert links <= hit.keys()
        assert all(k in hit for k in pnames)
        assert all(len(hit[l])==1 for l in links)
        for l in links:hit[l]=sorted(hit[l])
        for k,n in [("t32",5),("t33",5)]:
            grouped=[i for i in hit[k] if sum(hit[l]==[i] for l in links)==n]
            assert len(grouped)==1,(k,hit)
            hit[k]=grouped
    print(json.dumps(dict(source_word_sha256=sha(a.prior_word),docx_sha256=sha(a.word),pdf_sha256=sha(a.pdf),
                          inherited_xml_blocks=same,native_counts=forms,pages=reflow,a4=True,
                          rendering_agrees_per_page=True,locations=hit),indent=2,sort_keys=True))

if __name__=="__main__":
    run()
