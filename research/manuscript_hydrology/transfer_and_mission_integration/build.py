"""Apply new evidence to the exact clock-and-episode Markdown, without touching Word or PDF."""
import hashlib
import json
from pathlib import Path
import sys

src, edits, dst = map(Path, sys.argv[1:])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == "490d65aa838a4a4db4b582a8732f4e171e82d00b5b1c3e9979143607a499f455"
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
out = new.encode("utf-8")
assert hashlib.sha256(out).hexdigest() == "e98592405f8bcd96fd7498332764b133aa8a0121faf150eb8e7f7f0189031c45"
dst.write_bytes(out)
