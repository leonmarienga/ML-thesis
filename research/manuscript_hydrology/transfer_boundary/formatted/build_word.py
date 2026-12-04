"""Build the exact optional manuscript as editable DOCX with local review styling."""
import argparse
import os
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.parse import quote
import hashlib
import json

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

SOURCE = "593cfc10dbb56be7e7e419507f0e71cfbed60cfa42008627bfba32bb64b3f036"
REF = "38db2e465d025232c2841cda2473570e70cb4283"
ED = Path("research/followup_20261128/manuscript_integrated_arrival/edition")
REMOTE = "https://github.com/leonmarienga/ML-thesis/blob/"+REF+"/"
DIALECT = "markdown-tex_math_dollars+tex_math_single_backslash+gfm_auto_identifiers-implicit_figures"
TITLE_FILTER = """function Header(h)
if h.level == 1 then
return pandoc.Div({pandoc.Para(h.content)},pandoc.Attr('',{},{{'custom-style','Title'}}))
end
return h end
"""


def require(ok,msg):
    if not ok: raise ValueError(msg)


def style(base):
    d=Document(base)
    for s in d.sections:
        s.page_width=Inches(8.27);s.page_height=Inches(11.69)
        s.top_margin=Inches(.83);s.bottom_margin=Inches(.75)
        s.left_margin=Inches(.94);s.right_margin=Inches(.86)
        s.header_distance=Inches(.37);s.footer_distance=Inches(.36)
    for n in ('Normal','Body Text','First Paragraph','Compact','Caption','Image Caption',
              'Table Caption','Title','Subtitle','Heading 1','Heading 2','Heading 3','Heading 4'):
        if n not in d.styles: continue
        s=d.styles[n];s.font.name='Liberation Serif'
        s.font.color.rgb=RGBColor(0,0,0) if n=="Title" else RGBColor(0x19,0x22,0x30)
        s.font.size=Pt({'Title':22,'Subtitle':12,'Heading 1':18,'Heading 2':16,'Heading 3':12,'Heading 4':11,
                        'Caption':10,'Image Caption':10,'Table Caption':10,'Compact':10}.get(n,11))
        p=s.paragraph_format
        p.space_before=Pt(10 if n.startswith('Heading') else 0)
        p.space_after=Pt(5 if n!='Compact' else 2)
        p.line_spacing=1.12 if n in ('Normal','Body Text','First Paragraph') else 1.05
        if n in ('Title','Subtitle') or n.startswith('Heading'):p.keep_with_next=True
        if n=="Title":
            pPr=s._element.find(qn("w:pPr"))
            for border in pPr.findall(qn("w:pBdr")):
                pPr.remove(border)
    d.save(base)


def build(root,source,pins,out):
    ed=root/ED
    manifest=json.loads(pins.read_text())
    require(manifest["figure_commit"]==REF and manifest["edition"]==ED.as_posix(),"Unexpected resource manifest")
    raw=source.read_bytes()
    require(hashlib.sha256(raw).hexdigest()==SOURCE,"Source identity mismatch")
    src=raw.decode()
    presentation = {
        "Decision-unit and admission revision, 3 December 2026 (manuscript source; not formal submission)":
            "Episode integrity and transfer revision, 4 December 2026 (supervisor-review candidate; not formal submission)",
        "\n## List of figures\n":
            "\n- [Appendix Q Further evidence on what was available to decide](#appendix-q-further-evidence-on-what-was-available-to-decide)"
            "\n\n- [Appendix R Episode integrity, transfer sensitivity and scripted evaluation](#appendix-r-episode-integrity-transfer-sensitivity-and-scripted-evaluation)"
            "\n\n## List of figures\n",
        "\n## Chapter 1 Introduction\n":
            "\n- **Q1.** Follow-up source admission and fictional control results"
            "\n- **R1.** Checks on what may be scored or compared"
            "\n\n## Chapter 1 Introduction\n",
    }
    for old,new in presentation.items():
        require(src.count(old)==1,"Presentation marker changed: "+old)
        src=src.replace(old,new,1)
    # Only the new appendix uses dollar-sign math; preserve dollars in the base.
    prior, annex = src.split("\n## Appendix L ", 1)
    annex = re.sub(r"\$\$(.*?)\$\$", lambda m: r"\[" + m[1].strip() + r"\]", annex, flags=re.S)
    annex = re.sub(r"\$([^$\n]+)\$", lambda m: r"\(" + m[1] + r"\)", annex)
    require("$" not in annex, "Unconverted annex math")
    src = prior + "\n## Appendix L " + annex
    # Allow line breaks between, not inside, dollar values in the narrow T19 cell.
    run_on="$30.118M/$30.689M/$88.095M/$86.683M"
    require(src.count(run_on)==1,"T19 display token changed")
    src=src.replace(run_on,run_on.replace("/"," / "),1)
    with tempfile.TemporaryDirectory() as t:
        d=Path(t)
        factors={"svg_converted":0,"local_evidence_links_pinned":0}
        def link(m):
            u=m[2]; p,_,fragment=u.partition("#")
            orig=(ed/p).resolve()
            require(root in orig.parents,"Unsafe resource: "+p)
            if m[1]=="!":
                require(orig.is_file(),"Missing figure: "+p)
                raw=orig.read_bytes()
                blob=hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
                require(blob==manifest["figures"][p],"Figure digest mismatch: "+p)
                dest=d/orig.name
                if p.endswith(".svg"):
                    dest=dest.with_suffix(".png")
                    run=subprocess.run(["inkscape","--export-area-page","--export-width=2200",
                        "--export-filename",str(dest),str(orig)],capture_output=True)
                    require(run.returncode==0 and dest.stat().st_size>0,"Inkscape figure conversion: "+p)
                    factors["svg_converted"]+=1
                else:
                    dest.write_bytes(orig.read_bytes())
                return m[0].replace(u,dest.name)
            factors["local_evidence_links_pinned"]+=1
            remote_path=orig.relative_to(root).as_posix()
            require(manifest["evidence_links"][u]["path"]==remote_path,"Unpinned evidence: "+u)
            target=REMOTE+quote(remote_path,safe="/")+("#"+fragment if fragment else "")
            return m[0].replace("]("+u,"]("+target)
        src=re.sub(r"(!?)\[[^\]\n]*\]\((?!https?://|#)([^)]+)\)",link,src)
        require(factors=={"svg_converted":9,"local_evidence_links_pinned":23},"Unexpected resource counts: "+str(factors))
        (d/"source.md").write_text(src)
        (d/"layout.lua").write_text(TITLE_FILTER)
        default=subprocess.run(["pandoc","--print-default-data-file","reference.docx"],stdout=subprocess.PIPE,check=True)
        reference=d/"reference.docx"
        reference.write_bytes(default.stdout)
        style(reference)
        ans=subprocess.run(["pandoc","-f",DIALECT,"-t","docx","--reference-doc="+str(reference),
                    "--lua-filter=layout.lua","source.md","-o","pandoc.docx"],cwd=d,capture_output=True,check=True)
        require(not ans.stderr.strip(),ans.stderr.decode())
        doc=Document(d/"pandoc.docx")
        for para in doc.paragraphs:
            if re.match(r"^(?:Chapter [36]|Appendix [MOPQR])\b",para.text) and para.style.name=="Heading 2":
                para.paragraph_format.page_break_before=True
            if para.text.startswith(("Table ","Figure ")) and len(para.text)<1200:
                para.paragraph_format.keep_with_next=para.text.startswith("Table ")
        for table in doc.tables:
            trPr=table.rows[0]._tr.get_or_add_trPr()
            if trPr.find(qn("w:tblHeader")) is None:
                trPr.append(OxmlElement("w:tblHeader"))
            for row in table.rows:
                row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        # Keep the new 8-column method table readable and together on one page.
        m2 = [t for t in doc.tables if t.cell(0,0).text.strip()=="Mechanism"
              and len(t.columns)==8]
        require(len(m2)==1,"Expected the generated M2 table")
        wide=m2[0]
        wide.autofit=False
        for j,w in enumerate((1.12,.68,.72,.78,.65,.87,.87,.78)):
            wide.columns[j].width=Inches(w)
            for row in wide.rows:
                row.cells[j].width=Inches(w)
        for row in wide.rows[:-1]:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.keep_with_next=True
        # Keep the six-column N1 table together without crowding row labels.
        n1=[t for t in doc.tables if len(t.columns)==6 and t.cell(0,1).text.startswith("First wet saved minute")]
        require(len(n1)==1,"Expected the new native solver comparison table")
        n1=n1[0]
        n1.autofit=False
        for j,w in enumerate((.62,1.48,.98,.88,1.30,1.21)):
            n1.columns[j].width=Inches(w)
            for row in n1.rows:
                cell=row.cells[j]
                cell.width=Inches(w)
        for row in n1.rows[:-1]:
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.keep_with_next=True
        # Keep Appendix P on one page without reducing its type size.
        appendix_p=False
        for para in doc.paragraphs:
            if para.text.startswith("Appendix P ") and para.style.name=="Heading 2":
                appendix_p=True
            if para.text.startswith(("Appendix Q ","Appendix R ")) and para.style.name=="Heading 2":
                appendix_p=False
            if appendix_p:
                fmt=para.paragraph_format
                fmt.space_after=Pt(3)
                fmt.space_before=Pt(6 if para.style.name in ("Heading 2","Heading 3") else 0)
                fmt.line_spacing=1.0 if para.style.name in ("Normal","Body Text","First Paragraph") else 1.03
        p1=[t for t in doc.tables if t.cell(0,0).text.strip()=="Review quota"]
        require(len(p1)==1,"Expected exact Appendix P1 table")
        for row in p1[0].rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    para.paragraph_format.space_after=Pt(1)
                    para.paragraph_format.space_before=Pt(0)
                    para.paragraph_format.line_spacing=1.0
        for header,width in (("Question",(1.03,1.62,2.25,1.47)),("Check",(1.05,1.90,2.08,1.34))):
            found=[table for table in doc.tables if len(table.columns)==4 and table.cell(0,0).text.strip()==header]
            require(len(found)==1,"Expected linked evidence table "+header)
            table=found[0]
            table.autofit=False
            for j,w in enumerate(width):
                table.columns[j].width=Inches(w)
                for row in table.rows:
                    row.cells[j].width=Inches(w)
            for j,row in enumerate(table.rows):
                for cell in row.cells:
                    for paragraph in cell.paragraphs:
                        paragraph.paragraph_format.space_before=Pt(0)
                        paragraph.paragraph_format.space_after=Pt(2)
                        paragraph.paragraph_format.line_spacing=1.0
                        paragraph.paragraph_format.keep_with_next=j<len(table.rows)-1
        for section in doc.sections:
            footer=section.footer.paragraphs[0]
            footer.alignment=2
            f=OxmlElement("w:fldSimple")
            f.set(qn("w:instr"),"PAGE")
            footer._p.append(f)
        require(len(doc.tables)==29 and len(doc.inline_shapes)==11 and doc.paragraphs[0].style.name=="Title","Unexpected Word structure")
        doc.core_properties.author="Leon Marienga"
        doc.core_properties.title=doc.paragraphs[0].text
        doc.core_properties.subject="Episode integrity and transfer revision for supervisor review"
        doc.save(out)
    print(json.dumps({**factors,"tables":29,"figures":11,"source_sha256":SOURCE,"remote_evidence_commit":REF},
                     sort_keys=True,indent=2))


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo",type=Path)
    p.add_argument("source",type=Path)
    p.add_argument("pins",type=Path)
    p.add_argument("out",type=Path)
    x=p.parse_args()
    build(x.repo.resolve(),x.source.resolve(),x.pins.resolve(),x.out.resolve())

