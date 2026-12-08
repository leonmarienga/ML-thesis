"""Adapt only the pinned presentation of the preceding illustrated reading copy."""
from hashlib import sha256
from pathlib import Path
import sys


def adapt(old, new):
    text = old.read_text(encoding="utf-8")
    if sha256(text.encode()).hexdigest() != "e44960cd8310844021dd44c43ed70b836ae1e90631855c1fe62f75dddbb01ad4":
        raise ValueError("Unexpected prior reader builder")
    changes = [
        ("86fc4c8779623fa198d3afd4e2e949a283997afd8dce25d45c8ba9403a87f56d",
         "be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910"),
        ("Decision-unit and admission revision, 3 December 2026 (manuscript source; not formal submission)",
         "Evidence thresholds revision, 8 December 2026 (manuscript source; not formal submission)"),
        ("Reference sensitivity and durable review revision, 8 December 2026 (supervisor-review candidate; not formal submission)",
         "Evidence thresholds revision, 8 December 2026 (supervisor-review candidate; not formal submission)"),
        ("pagetitle=Reference sensitivity and durable review", "pagetitle=Evidence thresholds revision"),
        (".equation-scroll:focus-visible {outline:2px solid #125b73}",
         ".equation-scroll:focus-visible, #t24-comparison:focus-visible {outline:2px solid #125b73;outline-offset:2px}"),
        ("    output.write_bytes(result)", """    caption = rb'<p><strong>Table T24\\.</strong>(.*?)</p>(\\s*)<table>'
    result, tagged = re.subn(caption,
        rb'<p id="t24-caption"><strong>Table T24.</strong>\\1</p>\\2<table id="t24-comparison" tabindex="0" aria-labelledby="t24-caption">',
        result, flags=re.S)
    require(tagged == 1, "T24 table tagging mismatch")
    output.write_bytes(result)"""),
        ("    presentation = {", '''    t24 = "- **T24.** Synthetic severity-proxy calibration under prevalence and measurement shift"
    require(report.count(t24+"\\n")==1, "T24 index marker changed")
    report=report.replace(t24+"\\n", "", 1)
    primary = (
        "https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html",
        "https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_06-32_Mar06.pdf",
    )
    for uri in primary:
        require(report.count(uri)==1, "Primary reference marker changed")
        report=report.replace(uri, "<"+uri+">", 1)
    presentation = {'''),
        ('            "\\n- **Q1.** Follow-up source admission and fictional control results"',
         '            "\\n" + t24 +\n            "\\n- **Q1.** Follow-up source admission and fictional control results"'),
    ]
    for before, after in changes:
        if text.count(before) != 1:
            raise ValueError(f"Unexpected builder marker: {before}")
        text = text.replace(before, after, 1)
    with new.open("x", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    adapt(*map(Path, sys.argv[1:]))
