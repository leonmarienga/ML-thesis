"""Add the local scenario panel to the pinned viewer; never modify its data."""
import hashlib
import sys
from pathlib import Path

base = Path(__file__).parent
source = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(source).hexdigest() != "9ddf0fedf618e7e9e3df5a194890ecb1f88883d4a48a4917cba2d423f7e84203":
    raise SystemExit("Expected the unmodified supervisor-review viewer v2")
def insert(doc, marker, payload):
    if doc.count(marker) != 1:
        raise ValueError(f"Unexpected source structure: {marker!r}")
    return doc.replace(marker, payload + marker)
source = insert(source, b"</nav>", b'<a href="#i40-case">I-40 vehicle eligibility</a>\n')
source = insert(source, b"<footer>", (base / "i40-panel.html").read_bytes())
source = insert(source, b"</body>", b"<script>" + (base / "i40-panel.js").read_bytes() + b"</script>\n")
Path(sys.argv[2]).write_bytes(source)
