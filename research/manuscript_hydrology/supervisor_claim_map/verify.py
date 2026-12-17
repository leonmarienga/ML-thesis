"""Check claim locations and the walkthrough erratum without running thesis models."""
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

PDF_SHA = "1e376d9754bbbebb6c9f30ef331d573c9bca139f9f1454621fd8ef1c7ffefe0b"
ZIP_SHA = "3756fb51cfca9d0775036a466c22c03dce8c36663c73eaea94aa89a500fc27ab"
CLAIMS = {
    "historical_routing": {12: ("830/912", "used true obligations"), 28: ("91.01%", "$5.015 million")},
    "exploratory_20x": {29: ("135 examined declarations", "included zero"), 33: ("Exploratory: not promoted", "347.66M → 291.80M")},
    "tail_coverage": {34: ("281/308", "281/299", "0/9")},
    "synthetic_augmentation": {56: ("0/1 in every arm", "0/3 for real-only training", "1/3")},
    "physical_transfer": {56: ("2,259 comparisons are overlapping", "one already examined episode")},
    "human_comparison": {36: ("Matched scripted policy experiment",), 37: ("cannot stand in for participants",), 75: ("No participant evidence has been collected",)},
    "household_service": {100: ("one of four households per zone", "No real households")},
    "replay_boundary": {71: ("Full historical retraining", "No reserved FY2025 outcome is used.")},
}

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def require(ok, where):
    if not ok:
        raise ValueError(where)

def main(zip_path):
    require(digest(Path(zip_path).read_bytes()) == ZIP_SHA, "Wrong release ZIP")
    with ZipFile(zip_path) as z, tempfile.TemporaryDirectory() as tmp:
        raw = z.read("manuscript/Tail_Flow_Review.pdf")
        require(digest(raw) == PDF_SHA, "Wrong manuscript PDF")
        p = Path(tmp) / "edition.pdf"
        p.write_bytes(raw)
        pages = subprocess.check_output(["pdftotext", "-layout", str(p), "-"], text=True).split("\f")
        require(len(pages) == 101 and not pages[-1].strip(), "100 physical pages required")
        for key, places in CLAIMS.items():
            for index, phrases in places.items():
                s = re.sub(r"\s+", " ", pages[index - 1])
                for phrase in phrases:
                    require(phrase in s, f"{key} p{index}: {phrase}")
            print(key, ",".join(map(str, places)), "PASS")
        names = set(z.namelist())
        required = {"notebook/" + n for n in ("build.py", "SHA256SUMS", "INPUTS.json", "Evidence_Companion.executed.ipynb")}
        require(required <= names, "Notebook inputs missing")
        sums = z.read("notebook/SHA256SUMS").decode().splitlines()
        for row in sums:
            sha, rel = row.split(maxsplit=1)
            require(digest(z.read("notebook/" + rel.lstrip("*"))) == sha, "Notebook checksum " + rel)
        print("standalone notebook manifest", len(sums), "PASS")
        require("Overlay this revision" in z.read("notebook/REPORT.md").decode(), "Expected wording discrepancy not found")
        require('href="notebook/Evidence_Companion.executed.ipynb"' in z.read("START_HERE.html").decode(), "No local notebook entry")
        print("walkthrough erratum confirmed; archive unchanged")

if __name__ == "__main__":
    main(sys.argv[1])
