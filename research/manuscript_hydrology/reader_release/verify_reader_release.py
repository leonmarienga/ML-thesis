"""Verify/replay the exact Hydrology and Logistics supervisor-review ZIP."""
import argparse
import contextlib
import hashlib
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ARCHIVE = "3504b1506ae8bfef785760d09642b78c6d18f25be8cffb1336f35b2e9417c73a"
NAMES = {"Funding_Edition_Offline_Review.executed.ipynb", "Hydrology_Logistics_Research_Edition.docx",
         "Hydrology_Logistics_Research_Edition.pdf", "READ_FIRST.txt", "SHA256SUMS", "formatted-qa.json", "viewer-i40.html"}
FUND = "research/funding_rl"
VERIFY = FUND + "/verify_funding_edition.py"
CATALOG = FUND + "/funding_review_artifact_sha256.json"
PIN = {VERIFY:"95a718160c69d7b2226935bad49d93865468865f93237f3e8a03ea6108d71473",
       CATALOG:"cfae5aebeb950cb3c4cd445b4fecd38b6b40dc707b2c542472e6703274e1d4ae"}

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_release(path):
    content = path.read_bytes()
    require(len(content)==5428984 and sha(content)==ARCHIVE, "Delivered ZIP is not the fixed release")
    with ZipFile(io.BytesIO(content)) as z:
        require(len(z.namelist()) == len(NAMES) and set(z.namelist())==NAMES, "Unexpected package inventory")
        files = {name:z.read(name) for name in sorted(NAMES)}
    rows = files["SHA256SUMS"].decode().splitlines()
    pins = dict((name,s) for s,name in (line.split("  ",1) for line in rows))
    require(len(rows)==len(pins)==len(NAMES)-1 and set(pins)==NAMES-{"SHA256SUMS"}, "Invalid member manifest")
    require(all(sha(files[p])==h for p,h in pins.items()), "Member digest")
    return files

def collect_evidence(root, dest):
    catalog=(root/CATALOG).read_bytes()
    require(sha(catalog)==PIN[CATALOG],"Wrong funding artifact catalog")
    manifest=json.loads(catalog)
    paths=manifest["sha256_by_path"]
    require(manifest["artifact_commit"]=="70251840d013e727eade37baab91e3709b714928" and len(paths)==56,"Catalog scope")
    inventory = dict(paths)
    inventory.update(PIN)
    for path, digest in sorted(inventory.items()):
        source=(root/path).resolve()
        target=(dest/path).resolve()
        require(root in source.parents and dest in target.parents,"Non-local evidence path")
        data=source.read_bytes()
        require(sha(data)==digest,"Evidence digest: "+path)
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes(data)
    return len(inventory)

def replay_notebook(nb, evidence_root):
    if evidence_root is None:
        return {"scope":"not run; pinned funding evidence was not provided"}
    with tempfile.TemporaryDirectory(prefix="Thesis Funding Evidence ") as scratch:
        matched=collect_evidence(evidence_root,Path(scratch))
        os.environ["ML_THESIS_REPO"]=scratch
        cells=[c for c in nb["cells"] if c["cell_type"]=="code"]
        require([c["execution_count"] for c in cells]==list(range(1,7)),"Notebook ledger")
        namespace={"__name__":"__main__"}
        for cell in cells:
            expected=cell["outputs"]
            require(len(expected)==1 and expected[0]["output_type"]=="stream" and expected[0]["name"]=="stdout","Stored cell output")
            source="".join(cell["source"])
            with contextlib.redirect_stdout(io.StringIO()) as captured:
                exec(compile(source,cell["id"],"exec"),namespace)
            match = "".join(expected[0]["text"]) == captured.getvalue()
            require(match, "Notebook standard output differs: "+cell["id"])
        return {"scope":"six delivered code cells replayed with isolated CPython; archive checks, not retraining",
                "exact_stdout_cells":len(cells),"evidence_files_copied":matched}

def verify(path, evidence_root):
    files=read_release(path)
    with tempfile.TemporaryDirectory(prefix="Thesis Review Copy ") as folder:
        root=Path(folder)
        for name,data in files.items():
            (root/name).write_bytes(data)
        docx=next(root.glob("*.docx"))
        pdf=next(root.glob("*.pdf"))
        pdfinfo=subprocess.run(["pdfinfo",str(pdf)],check=True,text=True,capture_output=True).stdout
        pages=int(re.search(r"^Pages:\s+(\d+)",pdfinfo,re.M)[1])
        require(pages==38 and re.search(r"^Page size:.*\(A4\)",pdfinfo,re.M),"PDF layout")
        with ZipFile(docx) as document:
            W="{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
            M="{http://schemas.openxmlformats.org/officeDocument/2006/math}"
            x=ET.fromstring(document.read("word/document.xml"))
            require(len(list(x.iter(W+"tbl")))==19 and len(list(x.iter(M+"oMath")))==106,"Word tables/equations")
        nb=json.loads(next(root.glob("*.ipynb")).read_bytes())
        return {"archive_sha256":ARCHIVE,"verified_members":len(files),"pdf_pages":pages,"docx_tables":19,
                "docx_native_equations":106,"viewer_sha256":sha(files["viewer-i40.html"]),
                "notebook":replay_notebook(nb,evidence_root)}

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive",type=Path)
    parser.add_argument("--evidence-root",type=Path,help="Trusted checkout or directory of pinned funding artifacts")
    args=parser.parse_args()
    print(json.dumps(verify(args.archive.resolve(),args.evidence_root.resolve() if args.evidence_root else None),
                     indent=2,sort_keys=True))
