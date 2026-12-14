"""Render two inherited expressions more reliably without changing the estimands."""
from copy import deepcopy
import hashlib
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from lxml import etree

parent, source, final = map(Path,sys.argv[1:])
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha(parent.read_bytes())=="85b40730094bb1d5a2c52e2aedf626104a295018d75bd7727a12134e0ab0e9ff"
assert sha(source.read_bytes())=="70a60e7231c897ef5e6d19070128bdd92d1b6158e1634a9235c82591c3e39c38"
s=source.read_text()
W="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M="http://schemas.openxmlformats.org/officeDocument/2006/math"
N={"w":W,"m":M}
xmlpath="word/document.xml"
text=lambda p:"".join(p.xpath(".//w:t/text()",namespaces=N))
with ZipFile(parent) as z, TemporaryDirectory() as p:
    p=Path(p)
    root=etree.fromstring(z.read(xmlpath))
    ps=root.xpath("./w:body/w:p",namespaces=N)
    reward,=[x for x in ps if "the implemented reward is" in text(x)]
    # Keep all five terms. Use individual centered lines rather than the
    # nested aligned array (which drops rows in the PDF export).
    r0,=re.findall(r"the implemented reward is\n\\\[\n\\begin\{aligned\}\n(.+?)\n\\end\{aligned\}",s,re.S)
    equation_lines=[v.strip().replace("{}&","").lstrip("&") for v in r0.split(r"\\")]
    assert len(equation_lines)==5 and equation_lines[0].startswith("r_t=")
    assert equation_lines[0].count("|")==equation_lines[1].count("|")==2
    for i in (0,1):
        a,b,c=equation_lines[i].split("|"); equation_lines[i]=a+r"\operatorname{abs}("+b+")"+c

    equation_lines[-2:]=[r"\quad ".join(equation_lines[-2:])]
    objective,=[x for x in ps if "We distinguish" in text(x) and "probability ambiguity" in text(x)]
    line,=[x for x in s.splitlines() if "We distinguish" in x and "probability ambiguity" in x]
    line,subs=re.subn(r"\$([^$]+)\$",lambda m:r"\("+m[1].replace(r"\mathbb{E}",r"\operatorname{E}")+r"\)",line)
    assert subs==4
    md=p/"math.md"
    # Put a short prose label before each term so a display break cannot hide
    # the first objective, then retain the original non-oracle distinction.
    start,marker,tail=line.partition("We distinguish ")
    assert marker
    rx=r"\\\((.*?)\\\) \((declared distribution|worst world|probability ambiguity)\)"
    aims=re.findall(rx,tail)
    assert [label for _,label in aims]==["declared distribution","worst world","probability ambiguity"],aims
    rest="All non-oracle plans"+tail.split("All non-oracle plans",1)[1]
    objective_md="\n\n".join([start.strip(),
        *[label.capitalize()+r": \("+eq+r"\)." for eq,label in aims],rest])
    md.write_text("\n\n".join(r"\["+x+r"\]" for x in equation_lines)+"\n\n"+objective_md+"\n")
    frag=p/"math.docx"
    args=["pandoc","-f","markdown-tex_math_dollars+tex_math_single_backslash", "--reference-doc",str(parent),str(md),"-o",str(frag)]
    assert not subprocess.run(args,check=True,capture_output=True).stderr
    with ZipFile(frag) as u:
        rr=etree.fromstring(u.read(xmlpath))
        fresh=rr.xpath("./w:body/w:p",namespaces=N)
    assert len(fresh)==9,len(fresh)
    rp=reward.getnext()
    mblock=rp.find(f"{{{M}}}oMathPara")
    assert mblock is not None
    for q in fresh[:4]:
        assert len(q.xpath(".//m:oMath",namespaces=N))==1
        m=q.find(f"{{{M}}}oMathPara")
        assert m is not None
        n=deepcopy(rp)
        n.remove(n.find(f"{{{M}}}oMathPara"))
        n.append(deepcopy(m))
        pr=n.find(f"{{{W}}}pPr")
        etree.SubElement(pr,f"{{{W}}}spacing",{f"{{{W}}}before":"0",f"{{{W}}}after":"0"})

        rp.addprevious(n)
    rp.getparent().remove(rp)
    for q in fresh[4:]:
        assert not q.xpath(".//w:hyperlink|.//w:drawing",namespaces=N)
        objective.addprevious(deepcopy(q))
    objective.getparent().remove(objective)
    with ZipFile(final,"x") as out:
        for entry in z.infolist():
            v=etree.tostring(root,encoding="UTF-8",xml_declaration=True,standalone=True) if entry.filename==xmlpath else z.read(entry)
            out.writestr(entry,v)
