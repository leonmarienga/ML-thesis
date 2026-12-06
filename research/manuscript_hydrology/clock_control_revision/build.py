"""Insert the pinned RQ2 paragraphs without rewriting the parent Markdown."""
import hashlib
import sys
from pathlib import Path

EXPECTED_PARENT = "7aed49514aa756796d72f84e7bd0cde198fea744cfa9f60dcd1775783f31045a"
LANDMARKS = {
    b"methodology": b"In the two-packet fictional tabletop the AI-only comparator",
    b"results": b"The AI-only comparator and its stock updates replay exactly",
    b"discussion": b"Likewise, preserving minimum coverage is not the same",
}


def build(parent, inserts):
    if hashlib.sha256(parent).hexdigest() != EXPECTED_PARENT:
        raise ValueError("parent source digest mismatch")
    chunks = inserts.split(b"@@ ")
    parts = dict(chunk.strip().split(b"\n\n", 1) for chunk in chunks[1:])
    if chunks[0] or len(chunks) != 4 or set(parts) != set(LANDMARKS):
        raise ValueError("expected exactly three named edits")
    out = parent
    for name, lead in LANDMARKS.items():
        marker = b"\n\n" + lead
        if out.count(marker) != 1:
            raise ValueError(f"ambiguous insertion: {name!r}")
        out = out.replace(marker, b"\n\n" + parts[name] + b"\n\n" + lead, 1)
    return out


if __name__ == "__main__":
    parent, output = map(Path, sys.argv[1:])
    inserts = Path(__file__).with_name("INSERTIONS.md")
    output.write_bytes(build(parent.read_bytes(), inserts.read_bytes()))
