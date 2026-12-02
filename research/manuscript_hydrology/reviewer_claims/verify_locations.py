"""Check the exact shipped PDF and its selected reviewer-facing claim locations."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from zipfile import ZipFile

PINS = {
    "archive": "0b1093a320e09a95c6683edee856c4ec2518e7773a909cce9fa5c92e0c65e10d",
    "pdf": "7d243cb59dd1fa7a350f8705f55a958035b1e5ee6849bfafc44ef4af8397eac5",
}
CHECKS = {
    1: ("830", "91.01%"),
    9: ("830", "91.01%"),
    16: ("51.06%", "59.57%", "42.52%", "33.19%"),
    17: ("13,131", "274", "273", "Table T19."),
    19: ("347.66M", "291.80M", "Table T7."),
    20: ("281/308", "0/9", "293/308", "7/9", "2.155B"),
    21: ("40.30%", "30.80%", "46 nondominated"),
    22: ("25.03", "Matched scripted policy experiment"),
    26: ("19.3%", "15.2%", "selected district"),
    46: ("Appendix M Rainfall response and early-action implementation evidence",),
    47: ("1,000-household", "reached zero"),
}
def req(x,s):
    if not x: raise ValueError(s)

archive=Path(sys.argv[1])
req(hashlib.sha256(archive.read_bytes()).hexdigest()==PINS["archive"],"review archive changed")
with ZipFile(archive) as opened:
    pdf=opened.read("Process_Implementation_Revision.pdf")
req(hashlib.sha256(pdf).hexdigest()==PINS["pdf"],"shipped PDF changed")
out=subprocess.check_output(["pdftotext","-layout","-","-"],input=pdf).decode("utf-8")
pages=out.rstrip().split("\f")
req(len(pages)==47,"unexpected page count")
for i,phrases in CHECKS.items():
    normalized=" ".join(pages[i-1].split())
    missing=[p for p in phrases if p not in normalized]
    req(not missing,f"unexpected anchors on page {i}: {missing}")
print(json.dumps({"pdf_sha256":PINS["pdf"],"zip_sha256":PINS["archive"],"pdf_pages":len(pages),
    "verified_page_anchors":CHECKS,"method":"Poppler pdftotext -layout, whitespace normalized, exact PDF member pinned",
    "scope":"Page anchors only, not an independent recomputation, visual layout or submission check."},indent=2,sort_keys=True))
