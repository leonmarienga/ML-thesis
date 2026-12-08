"""Compare two clean proofs at semantic and rendered levels."""
from hashlib import sha256
import fitz,json,sys
from pathlib import Path
from lxml import etree as E
from zipfile import ZipFile
NAME="Thesis_Evidence_Thresholds_Revision"
CORE="docProps/core.xml"

def norm_core(raw):
    d=E.fromstring(raw)
    for tag in ("created","modified"):
        element=d.find("{http://purl.org/dc/terms/}"+tag)
        element.text="[timestamp]"
    return E.tostring(d,method="c14n")

def main(a,b):
    marks=[json.loads((p/"FORMAT.json").read_text()) for p in (a,b)]
    summary=[{k:v for k,v in r.items() if k not in ("word_sha256","pdf_sha256")} for r in marks]
    assert summary[0]==summary[1]
    with ZipFile(a/(NAME+".docx")) as x, ZipFile(b/(NAME+".docx")) as y:
        assert x.namelist()==y.namelist()
        different=[k for k in x.namelist() if x.read(k)!=y.read(k)]
        assert set(different)<={CORE} and norm_core(x.read(CORE))==norm_core(y.read(CORE))
    p,q=[fitz.open(x/(NAME+".pdf")) for x in (a,b)]
    assert len(p)==len(q)==69 and p.get_toc()==q.get_toc()
    digest=[]
    for x,y in zip(p,q):
        assert x.get_links()==y.get_links() and x.get_text()==y.get_text()
        a0=x.get_pixmap(alpha=False).samples
        b0=y.get_pixmap(alpha=False).samples
        assert a0==b0
        digest.append(sha256(a0).hexdigest())
    print(json.dumps({"same_word_payload_except":different,"pdf_pages_with_exact_text_links_and_pixels":len(p),
                      "pdf_raster_digest_sequence":sha256("".join(digest).encode()).hexdigest(),"word_rebuilt_sha256":marks[1]["word_sha256"],
                      "pdf_rebuilt_sha256":marks[1]["pdf_sha256"],"same_semantic_checks":True},sort_keys=True,indent=2))

if __name__=="__main__":main(*map(Path,sys.argv[1:]))
