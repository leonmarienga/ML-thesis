"""Usage: python verify.py path/to/review.zip (requires Poppler pdftotext)."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unicodedata
from zipfile import ZipFile

spec = Path(__file__).with_name("locators.json")
archive = Path(sys.argv[1])
assert hashlib.sha256(archive.read_bytes()).hexdigest() == (
    "3756fb51cfca9d0775036a466c22c03dce8c36663c73eaea94aa89a500fc27ab"
)
with ZipFile(archive) as bundle:
    pdf = bundle.read("manuscript/Tail_Flow_Review.pdf")
assert hashlib.sha256(pdf).hexdigest() == (
    "1e376d9754bbbebb6c9f30ef331d573c9bca139f9f1454621fd8ef1c7ffefe0b"
)
with tempfile.TemporaryDirectory() as tmp:
    fn = Path(tmp) / "copy.pdf"
    fn.write_bytes(pdf)
    extracted = subprocess.check_output(["pdftotext", "-layout", str(fn), "-"]).decode()
pages = extracted.rstrip("\f").split("\f")
assert len(pages) == 100
def normalize(value):
    return " ".join(unicodedata.normalize("NFKC", value).replace("\u00ad", "").split()).casefold()
checks = json.loads(spec.read_text())
assert list(checks) == [f"RQ{i}" for i in range(1, 6)]
for rq, rows in checks.items():
    for number, phrase in rows:
        page = pages[number - 1]
        assert re.search(rf"(?m)^\s*{number}\s*$", page), (rq, number, "printed page")
        assert normalize(phrase) in normalize(page), (rq, number, phrase)
    print(f"{rq}: {len(rows)} anchors verified")
print("Exact staged PDF/ZIP SHA-256; 100 pages; 21 anchors.")
