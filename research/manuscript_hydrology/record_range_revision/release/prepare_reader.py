"""Resolve archived reader links without changing manuscript prose."""
import csv
from hashlib import sha256
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote,urlsplit

raw,root,destination = map(Path,sys.argv[1:])
root=root.resolve()
place=root/"record-range"
pins=dict((n,h) for h,n in (
    row.split("  ",1) for row in (place/"archived-index/SHA256SUMS").read_text().splitlines()))
base = "evidence/research/followup_20261128/manuscript_integrated_arrival/edition/"
remote = {}
for batch in ("t32","t33"):
    with (place/f"source/{batch}/EVIDENCE.tsv").open() as fi:
        for x in csv.DictReader(fi,delimiter="\t"):
            key = f'https://github.com/leonmarienga/ML-thesis/blob/{x["commit"]}/{x["path"]}'
            path=f'source/{batch}/evidence/{x["key"]}.md'
            assert (place/path).is_file()
            remote[key] = path
used=set()
relative=set()
def link(m):
    value=m[2]
    if value in remote:
        used.add(value)
        return m[1]+escape(remote[value],quote=True)+m[3]
    info=urlsplit(value)
    if info.scheme or not info.path:
        return m[0]
    assert not(info.fragment or info.netloc or info.query)
    file = "evidence/research/"+info.path[9:] if info.path.startswith("../../../funding_rl/") else base+info.path
    p=(root/file).resolve()
    assert p.is_relative_to(root) and sha256(p.read_bytes()).hexdigest()==pins[file], file
    relative.add(file)
    return m[1]+"../"+escape(file,quote=True)+m[3]
text=raw.read_text()
text=re.sub(r'(<a\b[^>]*\bhref=")([^"]+)(")',link,text)
assert used==set(remote) and len(relative)==22
front = """<nav aria-label="Review package">
<p><strong>84-page supervisor-review edition.</strong> This reading copy does not replace the editable manuscript or official university template.</p>
<p><a href="../START_HERE.html">Package contents</a> · <a href="Thesis_Record_Range.pdf">PDF</a> · <a href="Thesis_Record_Range.docx">Word</a> · <a href="notebook/Record_Range_Verification.ipynb">Executed notebook</a></p>
</nav>"""
assert text.count("<body>")==1
text=text.replace("<body>","<body>\n"+front)
# Make wide tables scroll within the reader on narrow displays.
assert text.count("</head>")==1
text=text.replace("</head>","<style>@media(max-width:740px){table{display:block;overflow-x:auto;max-width:100%;}}</style>\n</head>")
with destination.open("x",encoding="utf-8") as out:
    out.write(text)
print("Verified 22 inherited evidence targets and mapped 10 T32/T33 reports to bundled copies.")
