"""Extract the two unchanged review manuscripts from the one sealed parent."""
import argparse
import hashlib
import zipfile
from pathlib import Path

PARENT = "a0ff25dd5274fc7368150306f2eb3b9b0da6579db8bb9df22b858bb46ea72bf2"
PREFIX = "evidence-units/"
MANUSCRIPTS = ("Thesis_Evidence_Units_and_Validation.docx", "Thesis_Evidence_Units_and_Validation.pdf")
README = """# Thesis manuscript: supervisor-review copy
Open the 77-page PDF first. Use the Word document to comment or propose edits.
Both files are byte-identical to the sealed 10 December 2026 review release.
This smaller copy contains only the manuscripts, not the evidence archive,
demos, executed notebook, or reproduction dependencies. See the full record:
https://github.com/leonmarienga/ML-thesis/blob/9befe233aeb699c0b1e6ef16aa01c36445c8a063/research/manuscript_hydrology/evidence_units_revision/release/REPORT.md

Supervisor-review copy only. It is not a university submission, an approved
participant study, or a field-tested operational tool.
"""

def sha(b):
    return hashlib.sha256(b).hexdigest()

def build(source, output):
    if sha(source.read_bytes()) != PARENT:
        raise ValueError("The sealed source archive is missing or has changed")
    with zipfile.ZipFile(source) as parent:
        entries = {n: parent.read(PREFIX+n) for n in MANUSCRIPTS}
    entries["READ_FIRST.md"] = README.encode("utf-8")
    entries["SHA256SUMS"] = "".join(f"{sha(entries[n])}  {n}\n" for n in sorted(entries)).encode()
    with zipfile.ZipFile(output, "x") as z:
        for n in sorted(entries):
            zi = zipfile.ZipInfo(n, (2026, 12, 10, 0, 0, 0))
            zi.create_system = 3
            zi.external_attr = 0o100644 << 16
            z.writestr(zi, entries[n], compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

if __name__ == "__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path)
    ap.add_argument("output", type=Path)
    args=ap.parse_args()
    build(args.source,args.output)
