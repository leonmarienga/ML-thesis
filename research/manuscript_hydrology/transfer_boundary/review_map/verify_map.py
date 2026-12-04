"""Read exact edition; verify page anchors without editing or rerendering it."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import csv, json, subprocess, sys, zipfile

p=Path(__file__).resolve().parent
a=Path(sys.argv[1]).read_bytes()
h=lambda data:sha256(data).hexdigest()
if len(a)!=11247523 or h(a)!="41f04effdc38e57f67c1e6b8264ebd342ff35117d347695e412d47e39cdfdfa5":
    raise ValueError("wrong immutable release archive")
import io
with zipfile.ZipFile(io.BytesIO(a)) as z:
    pdf=z.read("Thesis_Episode_Integrity_Transfer_Revision.pdf")
if h(pdf)!="db24abcf3e54a93fcf522312afa201c95867c2f775b732f94267fa619d36642f":
    raise ValueError("wrong immutable PDF")
raw=subprocess.run(["pdftotext","-layout","-","-"],input=pdf,check=True,capture_output=True).stdout.decode()
pages=raw.rstrip("\f\r\n").split("\f")
assert len(pages)==56 and all(t.strip() for t in pages)
counts=Counter()
for row in csv.DictReader((p/"PAGE_ANCHORS.tsv").open(),delimiter="\t"):
    n=int(row["page"])
    assert row["anchor"] in " ".join(pages[n-1].split()), (n,row["anchor"])
    counts[n]+=1
print(json.dumps(dict(archive_sha256=h(a),pdf_sha256=h(pdf),pdf_pages=len(pages),
    verified_anchors=sum(counts.values()),pages_with_anchors=dict(sorted(counts.items()))),
    sort_keys=True,indent=2))
