"""Apply the bounded evidence revision to the exact review-edition Markdown."""
from hashlib import sha256
from pathlib import Path
import re
import sys

if len(sys.argv) != 3:
    raise SystemExit("Usage: build_evidence_revision.py BASE.md NEW.md")
base, out = map(Path, sys.argv[1:])
raw = base.read_bytes()
if sha256(raw).hexdigest() != "3e9ee6191d38e990d0e5f08b34620bb1a9853641d06c481958b1b65956d2c0a3":
    raise SystemExit("Unexpected baseline source identity")
if base.resolve() == out.resolve():
    raise SystemExit("Use a separate output path")
text = raw.decode("utf-8")
parts = re.split(r"^<!-- ([A-Z]+) -->\n", Path(__file__).with_name("INSERTS.md").read_text(encoding="utf-8"), flags=re.M)
assert not parts[0]
chunks = dict(zip(parts[1::2], parts[2::2], strict=True))
assert len(chunks) == 6

def replace(old, new):
    global text
    if text.count(old) != 1:
        raise ValueError(f"Missing or ambiguous insertion point: {old!r}")
    text = text.replace(old, new)

def before(marker, key):
    replace(marker, chunks[key].strip() + "\n\n" + marker)

replace("Optional hydrology and logistics research edition, 30 November 2026 (not the fixed supervisor copy)",
        "Hydrology and logistics evidence revision, 30 November 2026 (research source; not a released review package)")
before("## List of figures", "CONTENTS")
before("## Chapter 1 Introduction", "TABLES")
before("## Chapter 4 Results", "METHODS")
before("## Chapter 5 Discussion and limitations", "RESULTS")
before("## Chapter 6 Conclusion", "DISCUSSION")
text = text.rstrip() + "\n\n" + chunks["APPENDIX"].strip() + "\n"
out.write_bytes(text.encode("utf-8"))
