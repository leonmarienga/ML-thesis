"""Reproduce the action-grain transcription from pinned Forest Service PDFs."""
from pathlib import Path
from datetime import datetime
from decimal import Decimal
from hashlib import sha256
import json
import re
import subprocess
import sys

root = Path(sys.argv[1])
digits = r"(?:\d{1,3}(?:,\d{3})*|\d+)\.\d{2}"
finance = re.compile(
    rf"(4724DR-HI-USDA-FS-\d\d) ({digits}) : (\d\d/\d\d/\d{{4}})\s+"
    rf"(\d\d) ({digits})"
)
footer = re.compile(
    r"MA#(1509-\d{6}) \(IFMIS Closed\)(?:, Amendment to MA#(1509-\d{6}))? as of "
    r"(\d\d/\d\d/\d{4})\s+Print Time: (\d\d/\d\d/\d{4} \d\d:\d\d)"
)
base = "https://www.fs.usda.gov/sites/default/files/2024-02/MA-4724DR-HI-USDA-"

def date(d):
    return datetime.strptime(d, "%m/%d/%Y").date().isoformat()

def cents(d):
    return int(100 * Decimal(d.replace(",", "")))

records = []
for line in Path(__file__).with_name("SOURCE_SHA256SUMS").read_text().splitlines():
    digest, name = line.split()
    pdf = root / name
    if sha256(pdf.read_bytes()).hexdigest() != digest:
        sys.exit("Source digest mismatch: " + name)
    if name == "FS-01-01.pdf":
        # Image-only iOS derivative. Transcribed from page 2 section VII and footer.
        # Finance/date and linked IFMIS numbers checked in raster; OCR confirms
        # action delta and IDs, not the highlighted cumulative amount.
        stable, delta, obligated, amendment, running = (
            "4724DR-HI-USDA-FS-01", "25,000.00", "08/31/2023", "01", "100,000.00"
        )
        action, previous, as_of, printed = (
            "1509-445905", "1509-444585", "08/31/2023", "08/31/2023 16:17"
        )
    else:
        page = subprocess.check_output(
            ["pdftotext", "-layout", "-f", "2", "-l", "2", str(pdf), "-"]
        ).decode("utf8")
        page = re.sub(r" +", " ", page)
        selected = "\n".join(
            line.strip() for line in page.splitlines()
            if re.match(r" *(?:4724DR-HI-USDA-FS-\d\d |0[0-9] [0-9,]+\.[0-9]{2}(?: IFMIS)?$)", line)
        )
        match = finance.fullmatch(re.sub(r" IFMIS$", "", selected))
        if not match:
            sys.exit(f"Finance layout not recognized for {name}: {selected!r}")
        stable, delta, obligated, amendment, running = match.groups()
        action, previous, as_of, printed = footer.search(page).groups()
    records.append(dict(
        stable_assignment=stable, ifmis_action=action, previous_ifmis_action=previous,
        amendment=int(amendment), obligated_date=date(obligated), ifmis_as_of_date=date(as_of),
        form_printed_clock=datetime.strptime(printed, "%m/%d/%Y %H:%M").isoformat(timespec="minutes"),
        action_cents=cents(delta), cumulative_cents=cents(running), source_sha256=digest,
        source_url=base+name+"#page=2", transcription="raster" if name=="FS-01-01.pdf" else "poppler"
    ))
records.sort(key=lambda row: (row["stable_assignment"],row["amendment"]))
assert len(records)==15 and len({r["ifmis_action"] for r in records})==15
print(json.dumps(records,indent=2))
