"""Verify exact edition and locate chosen anchors in the original PDF pages."""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

EXPECTED_HASH = "00e4c0d7d835b7d439fbe50536f9a262fa7bbbb59014ee2df537879a14834858"
ANCHORS = {
    1: ["830 correct classifications in 912 cases (91.01%)"],
    9: ["273/376 fresh baseline, 274/376"],
    10: ["four late rules used true obligations to gate held rows"],
    16: ["Raw accuracy rose from 51.06% to 59.57%"],
    17: ["+$13,131", "Three decisions changed across two episode groups"],
    18: ["five adjusted"],
    19: ["291.80M", "39 false alerts"],
    20: ["281/308", "0/9", "7/9", "$2.155B"],
    21: ["40.30% to 30.80%"],
    22: ["25.03 percentage points", "not human decision behavior"],
    23: ["15 matched simulated worlds"],
    26: ["19.3% and 15.2%", "missed the 5 December within-day peak"],
    33: ["Prospective tabletop evaluation"],
    41: ["15/48 worlds for total coverage"],
    46: ["Rainfall response and early-action implementation evidence"],
    47: ["the 1,000-household cash plan reached zero", "2,402 native minute/probe pairs"],
    48: ["6.26", "6.43", "14.20 km²", "255 rather than zero", "No rainfall value was used"],
}

pdf = Path(sys.argv[1])
digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
if digest != EXPECTED_HASH:
    raise SystemExit(f"Wrong PDF revision: {digest}")
info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
if not re.search(r"^Pages:\s+48$", info, re.MULTILINE):
    raise SystemExit("Expected exactly 48 PDF pages")
for page, items in ANCHORS.items():
    page_text = subprocess.check_output(
        ["pdftotext", "-f", str(page), "-l", str(page), "-layout", str(pdf), "-"], text=True
    )
    page_text = " ".join(page_text.split())
    for phrase in items:
        if phrase not in page_text:
            raise SystemExit(f"Missing page {page} anchor: {phrase}")
print(json.dumps({"pdf_sha256": digest, "pages": 48, "pages_checked": len(ANCHORS),
                  "anchors_checked": sum(map(len, ANCHORS.values()))}, indent=2))
