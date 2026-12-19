"""Apply new evidence to the exact paired-support Markdown, without touching Word or PDF."""
import hashlib
import json
from pathlib import Path
import sys

src, edits, dst = map(Path, sys.argv[1:])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "cf0b35f78cefb5cb23f240e105f8975afb598344a90b4c5b5d791d0aad29ddb3"
old = raw.decode("utf-8")
new = old
blocks = json.loads(edits.read_text(encoding="utf-8"))
for anchor, section in blocks.items():
    key = "\n" + anchor + "\n"
    assert new.count(key) == 1 and section not in new
    new = new.replace(key, "\n" + section + anchor + "\n", 1)
roundtrip = new
for section in blocks.values():
    assert roundtrip.count(section) == 1
    roundtrip = roundtrip.replace(section, "", 1)
assert roundtrip.encode("utf-8") == raw
assert new.count("\n## Chapter ") == 6
dst.write_bytes(new.encode("utf-8"))
