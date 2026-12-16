"""Build a review-only successor from pinned, locally supplied inputs."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import sys
from zipfile import ZipFile, ZipInfo

HERE = Path(__file__).resolve().parent
BASE_SHA = "d60eee9d123bead4429ea85e9cbf93c57206ae2227333b8c05c88d94e7089a98"
NATIVE = {
    "Review_Candidate.pdf": "34359049edd428915284e53c4525b1ab14866ff60d11fcbe57a824d95e665c74",
    "Review_Candidate.docx": "476ef442dbfc574c84bb4a12b3a4919e9ebd2c28646fc9bdbd3d0c0c6a8004a5",
    "Review_Manuscript_Source.md": "1514d979ae08a76891ffaa3a3d016247e7b12ab00ea57a3fa0698dcaa5ef1442",
}

def sha(b): return hashlib.sha256(b).hexdigest()
def git(b): return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()
def check_name(name):
    p = PurePosixPath(name)
    if not name or p.is_absolute() or ".." in p.parts or str(p) != name or "\\" in name:
        raise ValueError("invalid archive member")
    return name
def checksums(items):
    return "".join(f"{sha(b)}  {key}\n" for key,b in sorted(items.items())).encode()

base, native, staged, target = [Path(p) for p in sys.argv[1:]]
raw = base.read_bytes()
assert sha(raw) == BASE_SHA
with ZipFile(io.BytesIO(raw)) as origin:
    assert len(origin.namelist()) == len(set(origin.namelist())) == 64
    items={check_name(n):origin.read(n) for n in origin.namelist()}
old=items.pop("SHA256SUMS")
assert dict((p,h) for h,p in (line.split("  ",1) for line in old.decode().splitlines())) == {p:sha(b) for p,b in items.items()}
for filename, expected in NATIVE.items():
    candidate=(native/filename).read_bytes()
    assert sha(candidate) == expected
    key={"Review_Candidate.pdf":"Thesis_Appendix_W.pdf","Review_Candidate.docx":"Thesis_Appendix_W.docx","Review_Manuscript_Source.md":"Manuscript_Source.md"}[filename]
    if filename.endswith(".md"):
        assert candidate.startswith(items["manuscript/Manuscript_Source.md"])
    items["manuscript/"+key]=candidate
for ext in ("pdf","docx"): del items[f"manuscript/Thesis_T43.{ext}"]

page = items["START_HERE.html"].decode()
edits = {
    "Evidence and Timing Revision":"Appendix W Review Revision",
    "95-page PDF":"97-page PDF",
    "manuscript/Thesis_T43.":"manuscript/Thesis_Appendix_W.",
    "<li><a href=\"manuscript/REVIEW_MAP.md\">":"<li><a href=\"manuscript/Thesis_Appendix_W.pdf#page=96\">Read Appendix W (pages 96–97)</a></li>\n<li><a href=\"manuscript/REVIEW_MAP.md\">",
    "</ul><p>Notices":"<li><a href=\"evidence/research/prototype/paired_service_view/Viewer.html\">Compare units and complete household service in fictional scenarios</a></li>\n</ul><p>Notices",
    "<li><a href=\"SHA256SUMS\">":"<li><a href=\"evidence/research/funding_rl/fiona_cop_late/REPORT.md\">Check the archived Fiona funding snapshots</a>.</li>\n<li><a href=\"SHA256SUMS\">",
    "The original T42 and T33 editions remain separate and unchanged.":"T43 and the earlier editions remain unchanged as separate archives.",
}
for a,b in edits.items():
    assert a in page
    page=page.replace(a,b)
items["START_HERE.html"]=page.encode()
p="manuscript/REVIEW_MAP.md"
items[p]=(items[p].decode().replace("95-page PDF","97-page PDF").replace("7931453219243430fe1290f8445e9e296382f1957688658a83d2e3f4fb43fdb0",NATIVE["Review_Candidate.pdf"]).replace("| References | 68 |","| References | 68 |\n| Appendix W, W.1–W.3 | 96 |\n| W.4 Funding maturity, W.5 Complete household service | 97 |")).encode()
p="manuscript/LOCATORS.json"
loc=json.loads(items[p])
loc["locators"].update({"Appendix W Evidence admission":96,"W.4 Obligation maturity after day 180":97,"W.5 From units delivered to complete household service":97})
loc["pdf_sha256"]=NATIVE["Review_Candidate.pdf"]
loc["full_page_raster_matches_to_delivered_T43"]=95
del loc["full_page_raster_matches_to_reviewed_intermediate"]
del loc["changed_after_indent_repair"]
items[p]=(json.dumps(loc,sort_keys=True,indent=2)+"\n").encode()
pins=(HERE/"ADDED_INPUTS.json").read_bytes()
for record in json.loads(pins):
    n=check_name(record["path"])
    key="evidence/"+n
    assert key not in items
    data=(staged/n).read_bytes()
    assert git(data)==record["blob_sha1"],n
    items[key]=data
items["evidence/ADDED_INPUTS.json"]=pins
items["SHA256SUMS"]=checksums(items)
with ZipFile(target,"w") as out:
    for name,b in sorted(items.items()):
        info=ZipInfo(name,(2026,12,16,0,0,0))
        info.create_system=3
        info.external_attr=0o100644<<16
        out.writestr(info,b,compress_type=8,compresslevel=9)
print(len(items),sha(target.read_bytes()))
