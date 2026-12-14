"""Stage a deterministic review candidate while preserving the exact T33 package."""
from hashlib import file_digest
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

p,source,extras,archive,out = map(Path,sys.argv[1:])
root=Path(__file__).resolve().parent
manifest={
 "START_HERE.html":root/"START_HERE.html",
 "manuscript/Thesis_T42.docx":p/"first/Thesis_T42.docx",
 "manuscript/Thesis_T42.pdf":p/"first/Thesis_T42.pdf",
 "manuscript/FORMAT.json":p/"FORMAT.json",
 "manuscript/NAVIGATION.json":p/"NAVIGATION.json",
 "manuscript/EXHIBITS.json":p/"EXHIBITS.json",
 "manuscript/REVIEW_MAP.md":root/"REVIEW_MAP.md",
 "manuscript/Manuscript_Source.md":source,
 "appendices/Sealed_T33_Review.zip":archive
}
names={
  "notebook": "Evidence_Companion.executed.ipynb INPUTS.json REPORT.md SHA256SUMS TRANSCRIPT.txt build.py cells.py",
  "prototype":"EXAMPLE.json MODEL.json MODEL_DIGEST.txt REPORT.md SHA256SUMS VERIFICATION.txt build.py check.py test_browser.py upstream.html viewer.html"
}
for k,items in names.items():
    for f in items.split(): manifest[f"{k}/{f}"]=extras/k/f
    if k=="notebook":
        for f in sorted((extras/k/"inputs").rglob("*")):
            if f.is_file():manifest[f.relative_to(extras).as_posix()]=f
def sha(f):
    with f.open("rb") as x:return file_digest(x,"sha256").hexdigest()
expect={
    "appendices/Sealed_T33_Review.zip":"6cec84af3ccc33e4444db0881ffb0e1de7d6a465686134b880d9b1d84dae814f",
    "manuscript/Manuscript_Source.md":"70a60e7231c897ef5e6d19070128bdd92d1b6158e1634a9235c82591c3e39c38",
    "manuscript/Thesis_T42.docx":"85b40730094bb1d5a2c52e2aedf626104a295018d75bd7727a12134e0ab0e9ff",
    "manuscript/Thesis_T42.pdf":"c38c5c723dc46b66e3b51aa5820f078d0bb6d9378756567ce4e3e45e1a9d0d0b",
    "notebook/Evidence_Companion.executed.ipynb":"bb754898a05e9ab93d24ab26baf4c5145c5f3b249eb1f91b2c61e0c1af095b50"
}
digests={k:sha(v) for k,v in manifest.items()}
assert all(digests[k]==v for k,v in expect.items())
for k in names:
    for line in (extras/k/"SHA256SUMS").read_text().splitlines():
        x,f=line.split(maxsplit=1)
        assert digests[k+"/"+f.strip()]==x
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        if tag=="a": assert dict(attrs)["href"] in manifest
Links().feed(manifest["START_HERE.html"].read_text())
with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=6) as z:
    for key in sorted(set(manifest)|{"SHA256SUMS"}):
        assert ".." not in PurePosixPath(key).parts
        item=ZipInfo(key,(2026,12,14,0,0,0))
        item.compress_type=ZIP_DEFLATED
        item.external_attr=0o100644<<16
        raw=manifest[key].read_bytes() if key in manifest else "".join(f"{digests[k]}  {k}\n" for k in sorted(digests)).encode()
        z.writestr(item,raw,compresslevel=6)
with ZipFile(out) as z:
    assert len(z.namelist())==len(manifest)+1
    from hashlib import sha256
    for k,v in digests.items(): assert sha256(z.read(k)).hexdigest()==v
print(f"{sha(out)} {out.stat().st_size} bytes {len(manifest)} files plus manifest")
