"""Compare two clean format results, allowing only known Word/PDF timestamps."""
import fitz,json,sys,zipfile
from pathlib import Path
from lxml import etree as E
first, second = map(Path,sys.argv[1:])
name="Thesis_Reference_Sensitivity_And_Durable_Review"
a,b=(json.loads((p/"FORMAT.json").read_text()) for p in (first,second))
qa=a.keys()-{"word_sha256","pdf_sha256"}
assert a.keys()==b.keys() and all(a[k]==b[k] for k in qa)
core="docProps/core.xml"
def metadata(raw):
    doc=E.fromstring(raw)
    for tag in ("created","modified"):
        doc.find("{http://purl.org/dc/terms/}"+tag).text="[timestamp]"
    return E.tostring(doc,method="c14n")
with zipfile.ZipFile(first/(name+".docx")) as x,zipfile.ZipFile(second/(name+".docx")) as y:
    assert x.namelist()==y.namelist()
    diffs=[k for k in x.namelist() if x.read(k)!=y.read(k)]
    assert set(diffs)<={core},diffs
    assert metadata(x.read(core))==metadata(y.read(core))
p,q=(fitz.open(x/(name+".pdf")) for x in (first,second))
assert len(p)==len(q)==67
assert [x.get_links() for x in p]==[x.get_links() for x in q]
for x,y in zip(p,q):
    assert x.get_text()==y.get_text()
    assert x.get_pixmap(alpha=False).samples == y.get_pixmap(alpha=False).samples
print(json.dumps({"same_docx_payload_except":diffs,"same_structural_qa":True,
                  "same_pdf_text_links_and_page_rasters":len(p),
                  "rebuild_word_sha256":b["word_sha256"],"rebuild_pdf_sha256":b["pdf_sha256"]},
                  sort_keys=True,indent=2))
