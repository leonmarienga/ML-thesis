"""Advance the exact Evidence Thresholds reader to Decision Assurance."""
from hashlib import sha256
from pathlib import Path
from sys import argv

old, out = map(Path, argv[1:])
raw = old.read_bytes()
if sha256(raw).hexdigest() != "72b95a5a37403d3cf81bbccd3b6308ff305b54b12a969f869a1d0270b0a89646":
    raise ValueError("incorrect parent reader builder")
text = raw.decode()
edits = [
    ("be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910",
     "08f43bc16b1734476dd3c2e521b140e2fc7e77da169e4b4959a354b35c576b81"),
    ("Evidence thresholds revision, 8 December 2026 (manuscript source; not formal submission)",
     "Decision assurance revision, 9 December 2026 (manuscript source; not formal submission)"),
    ("Evidence thresholds revision, 8 December 2026 (supervisor-review candidate; not formal submission)",
     "Decision assurance revision, 9 December 2026 (supervisor-review candidate; not formal submission)"),
    ("pagetitle=Evidence thresholds revision", "pagetitle=Decision assurance revision"),
    ("#t24-comparison:focus-visible", "#t24-comparison:focus-visible, #t25-comparison:focus-visible"),
    ("pre {overflow:auto}",
     "pre {overflow:auto} @media (max-width:600px) {#t25-comparison th:first-child {min-width:12ch} #t25-comparison th:not(:first-child) {min-width:30ch}}"),
    ("    output.write_bytes(result)", r'''    extra = rb'<p><strong>Table T25\.</strong>(.*?)</p>(\s*)<table>'
    result, tagged = re.subn(extra,
        rb'<p id="t25-caption"><strong>Table T25.</strong>\1</p>\2<table id="t25-comparison" tabindex="0" aria-labelledby="t25-caption">',
        result, flags=re.S)
    require(tagged == 1, "T25 table tagging mismatch")
    output.write_bytes(result)'''),
]
for before, after in edits:
    if text.count(before) != 1:
        raise ValueError(before)
    text = text.replace(before, after, 1)
with out.open("x",encoding="utf-8") as f:
    f.write(text)
