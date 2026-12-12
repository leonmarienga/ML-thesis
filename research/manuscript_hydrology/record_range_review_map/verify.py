"""Check page locators and exhibit paths for one immutable review ZIP."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

spec=json.loads(Path(__file__).with_name("LOCATORS.json").read_text())
archive=Path(sys.argv[1])
def digest(data):
    return hashlib.sha256(data).hexdigest()
def require(ok,context):
    if not ok:
        raise SystemExit(context)
require(digest(archive.read_bytes())==spec["archive_sha256"],"wrong review ZIP")
with ZipFile(archive) as source:
    require(all(source.getinfo(name).file_size>0 for name in spec["file_exhibits"]),
            "missing or empty review exhibit")
    pdf=source.read(spec["pdf"])
require(digest(pdf)==spec["pdf_sha256"],"wrong review PDF")
with tempfile.TemporaryDirectory() as tmp:
    file=Path(tmp)/"review.pdf"
    file.write_bytes(pdf)
    pages=subprocess.check_output(["pdfinfo",str(file)],text=True)
    require(re.search(r"^Pages:\s+"+str(spec["pdf_page_count"])+r"\s*$",pages,re.M),"wrong page count")
    page_text=subprocess.check_output(["pdftotext",str(file),"-"],text=True).split("\f")
    for entry in spec["checks"]:
        require(entry["contains"] in " ".join(page_text[entry["page"]-1].split()),entry["label"])
print(f'{len(spec["checks"])} PDF locators and {len(spec["file_exhibits"])} archive exhibits verified.')
