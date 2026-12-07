"""Independent structural and content comparisons for the six-chapter Word/A4 proof."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

import fitz
from lxml import etree as E

docx, pdf, old_docx, old_pdf, inserts = map(Path, sys.argv[1:])
W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R="{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
P="{http://schemas.openxmlformats.org/package/2006/relationships}"
M="{http://schemas.openxmlformats.org/officeDocument/2006/math}"
link_pattern = re.compile(r"\[([^]]+)\]\((https://github\.com/[^)]+)\)")
PARENT_SHA = "7f34cf3c766b7de6122d7f2efeab48b95e93999a81fbe7eb869b29504a1d3d29"
PARENT_PDF_SHA = "6a9ec58e68323f0bf16344e57ba7d1ff0ba6cbfe94c714b3bc0166f56d3c2399"
def sha(data):
    return hashlib.sha256(data).hexdigest()
assert sha(old_docx.read_bytes()) == PARENT_SHA
assert sha(old_pdf.read_bytes()) == PARENT_PDF_SHA
def text(x):
    return "".join(n.text or "" for n in x.iter(W+"t"))
def norm(x):
    return " ".join(x.split()).translate(str.maketrans({"’":"'","‘":"'","“":'"',"”":'"'}))
def parse(p):
    with ZipFile(p) as z:
        root = E.fromstring(z.read("word/document.xml"))
        rel = E.fromstring(z.read("word/_rels/document.xml.rels"))
        media = Counter(sha(z.read(n)) for n in z.namelist() if n.startswith("word/media/"))
    return root, {x.get("Id"): x.get("Target") for x in rel.iter(P+"Relationship")
                  if x.get("TargetMode")=="External"}, media

old, old_links, old_media = parse(old_docx)
new, new_links, new_media = parse(docx)
assert old_media == new_media and sum(new_media.values()) == 11
def normalized_doc(root):
    for p in root.iter(W+"p"):
        raw = text(p)
        yield re.sub(r"(Gauge sampling and allocation objectives revision, 7 December 2026|Reference sensitivity and durable review revision, 8 December 2026)", "[edition label]", raw)
a,b = list(normalized_doc(old)),list(normalized_doc(new))
i = 0
extra = []
for line in b:
    if i < len(a) and line == a[i]:
        i += 1
    else:
        extra.append(norm(line))
assert i == len(a) == 1517 and len(extra) == 39
markdown = re.sub(r"(?m)^@@ [^\n]+\n","",inserts.read_text())
plain = subprocess.run(["pandoc","-f","markdown-tex_math_dollars","-t","plain","--wrap=none"],
                       input=markdown,text=True,capture_output=True,check=True).stdout
for block in [norm(x) for x in plain.split("\n\n") if x.strip()]:
    if "Two-day total" in block:
        continue  # table checked natively below
    assert block in extra,block

links_expected = {u for _,u in link_pattern.findall(markdown)}
assert len(links_expected)==6 and set(new_links.values())-set(old_links.values()) == links_expected
assert set(old_links.values()).issubset(new_links.values())
before_math = [E.tostring(x,method="c14n",exclusive=True) for x in old.iter(M+"oMath")]
after_math = [E.tostring(x,method="c14n",exclusive=True) for x in new.iter(M+"oMath")]
assert before_math == after_math and len(after_math) == 132
internal = Counter(h.get(W+"anchor") for h in new.iter(W+"hyperlink") if h.get(W+"anchor"))
navigated = {e.get(W+"name"): e.getparent() for e in new.iter(W+"bookmarkStart")}
assert len(internal)==30 and sum(internal.values())==32
for k in internal:
    p = navigated[k]
    assert p.tag == W+"p" and p.find(W+"pPr/"+W+"pStyle").get(W+"val")=="Heading2"

tables = list(new.iter(W+"tbl"))
assert len(tables)==34 and len(list(old.iter(W+"tbl")))==33
grid = [[norm(text(tc)) for tc in row.findall(W+"tc")] for t in tables
        if "CHIRPS3-GEFS, nominal 18 March" in text(t) for row in t.findall(W+"tr")]
assert grid==[
    ["Field","21 March 2026","22 March 2026","Two-day total"],
    ["CHIRPS3-GEFS, nominal 18 March","25.64","19.00","44.64"],
    ["CHIRPS3-GEFS, nominal 19 March","30.09","22.72","52.81"],
    ["Final CHIRPS3 SAT","29.29","38.45","67.74"],
    ["Final CHIRPS3 RNL","22.81","24.30","47.11"],
]
d, old_d = fitz.open(pdf), fitz.open(old_pdf)
assert len(d)==67 and len(old_d)==65
assert all(abs(p.rect.width-595.304)<.05 and abs(p.rect.height-841.89)<.05 for p in d)
assert all(len(" ".join(p.get_text().split()))>150 for p in d)
ptext=[norm(p.get_text()) for p in d]
markers={}
for marker in (
        "T23. Archived rainfall on the Ahero bridge-proxy catchment",
        "3.21 Fixed rainfall support, accounting vintages and durable review",
        "4.21 Reference sensitivity, dated ledgers and reproducible review",
        "Table T23. Area-weighted archived and reference rainfall",
        "The Katrina accounting screen verified 23 published quantities",
        "The request-layer replay checked 39 public responses",
        "5.14 What the archive and the reviewer workflow validate",
        "The new RQ2 comparison strengthens the case",
        "The separate archive-reference, accounting-vintage and durable-review checks"):
    matches=[i+1 for i,p in enumerate(ptext) if marker in p]
    assert len(matches)==1,(marker,matches)
    markers[marker]=matches[0]
for value in ("91.01%","143 reserved FY2025"):
    assert any(value in pg for pg in ptext)
assert set(("25.64","19.00","44.64","30.09","22.72","52.81","29.29","38.45","67.74",
            "22.81","24.30","47.11")).issubset(set(ptext[33].split()))
toc = {title: n for _,title,n in d.get_toc() if title.startswith(("3.21","4.21","5.14","Chapter 6","Appendix V","References"))}
assert len(toc)==6 and toc["References"]==41
located={}
goto=[]
for p in d:
    for l in p.get_links():
        if l.get("uri") in links_expected:
            assert p.rect.contains(l["from"])
            located.setdefault(l["uri"],set()).add(p.number+1)
        if l["kind"]==fitz.LINK_GOTO:
            assert 0<=l["page"]<len(d) and p.rect.contains(l["from"])
            goto.append((p.number+1,l["page"]+1))
assert len(goto)==32 and set(located)==links_expected
def pixels(page):
    return sha(page.get_pixmap(matrix=fitz.Matrix(1,1),clip=fitz.Rect(26,18,page.rect.width-26,page.rect.height-45),alpha=False).samples)
parent_rasters={pixels(p) for p in old_d}
matched=[p.number+1 for p in d if pixels(p) in parent_rasters]
print(json.dumps({
    "word_sha256":sha(docx.read_bytes()),"pdf_sha256":sha(pdf.read_bytes()),
    "parent_word_paragraphs_preserved":i,"new_word_paragraphs_and_table_cells":len(extra),
    "word_mathematics_exact":len(after_math),"word_preserved_media":sum(new_media.values()),
    "word_tables":len(tables),"word_and_pdf_internal_links":len(goto),
    "pdf_pages_a4":len(d),"pdf_pages_raster_match_excluding_footer":matched,
    "pdf_new_text_pages":markers,"pdf_outline_pages":toc,
    "pdf_new_evidence_links":{u:sorted(n) for u,n in located.items()},
},indent=2,sort_keys=True))
