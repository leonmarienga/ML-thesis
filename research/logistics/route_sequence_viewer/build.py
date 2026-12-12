"""Build one offline HTML replay from the exact archived RQ4 ledger."""
import hashlib
from pathlib import Path
import json
import sys

PIN = "bfe4b538b5c4d538aa02f384b0fae8e3d0a1ab5298d2a344a03b0032e92eee45"
source, destination = map(Path, sys.argv[1:])
raw = source.read_bytes()
if hashlib.sha256(raw).hexdigest() != PIN:
    sys.exit("Pinned RQ4 ledger does not match; no output written.")
template = Path(__file__).with_name("viewer.template.html").read_text(encoding="utf-8")
assert template.count("@@LEDGER@@") == 1
encoded = json.dumps(json.loads(raw), ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c")
destination.write_bytes(template.replace("@@LEDGER@@", encoded).encode("utf-8"))
