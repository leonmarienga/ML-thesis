"""Rebuild the post-seal source from the exact delivered Markdown parent."""
from hashlib import sha256
from pathlib import Path
import re
import sys

def revise(parent, additions):
    if sha256(parent).hexdigest() != "be1f7617d4cf446fe687b1a1efd3f76fee91768ea1aa8b5386e570e38dafc910":
        raise ValueError("not the delivered Evidence Thresholds manuscript source")
    doc = parent.decode()
    sections = re.split(r"(?m)^<!-- [3456] -->\n", additions.decode())
    assert len(sections) == 5 and not sections[0]
    def only(old, new):
        nonlocal doc
        if doc.count(old) != 1:
            raise ValueError(f"expected a unique anchor: {old!r}")
        doc = doc.replace(old, new)
    for anchor,section in zip(("## Chapter 4 Results","## Chapter 5 Discussion and limitations",
                              "## Chapter 6 Conclusion","## References"),sections[1:]):
        only("\n"+anchor+"\n", "\n"+section.strip()+"\n\n"+anchor+"\n")
    only("Evidence thresholds revision, 8 December 2026",
         "Decision assurance revision, 9 December 2026")
    only("- **L1.**", "- **T25.** Follow-up evidence checks and their interpretation limits\n- **L1.**")
    return doc.encode()

if __name__ == "__main__":
    old, inserts, new = map(Path, sys.argv[1:])
    new.write_bytes(revise(old.read_bytes(), inserts.read_bytes()))
