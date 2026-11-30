"""Create the review ZIP from explicit formatted, notebook and evidence files."""
import json
from hashlib import sha256
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
import sys

review, notebook, evidence, former, target=map(Path,sys.argv[1:])
names=["READ_FIRST.txt","Consolidated_Research_Edition.docx","format-receipt.json"]
items={name:(review/name).read_bytes() for name in names}
items["Consolidated_Research_Edition.pdf"]=(review/"qa-final/Consolidated_Research_Edition.pdf").read_bytes()
with ZipFile(former) as z:
    items["viewer-i40.html"]=z.read("viewer-i40.html")
for name in ("Thesis_Archive_Reproduction.ipynb","Thesis_Archive_Reproduction.executed.ipynb",
             "run_notebook.py","observed-python312.constraints"):
    items[f"notebook/{name}"]=(notebook/name).read_bytes()
catalog=evidence / "research/funding_rl/funding_review_artifact_sha256.json"
allow=set(json.loads(catalog.read_bytes())["sha256_by_path"])
allow.update(("research/funding_rl/funding_review_artifact_sha256.json",
    "research/funding_rl/verify_funding_edition.py",
    "research/streamflow_vintage/cnrfc_napa_cohort/verified-samples.json",
    "research/notice_vintage_grid/ledger.csv.gz", "research/notice_vintage_grid/summary.json"))
assert len(allow)==61
for name in sorted(allow):
    p=(evidence/name).resolve()
    assert evidence.resolve() in p.parents and p.is_file()
    items[f"evidence/{name}"]=p.read_bytes()
items["SHA256SUMS"]="".join(f"{sha256(data).hexdigest()}  {name}\n" for name,data in sorted(items.items())).encode()
with ZipFile(target,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
    for name,data in sorted(items.items()):
        entry=ZipInfo(name,(2026,11,30,12,0,0))
        z.writestr(entry,data,compress_type=ZIP_DEFLATED,compresslevel=9)
