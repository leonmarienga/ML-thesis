"""Build the source-only supplement from the exact delivered-edition source."""
from hashlib import sha256
from pathlib import Path
import re
import sys

old, user_insertions, out = map(Path,sys.argv[1:])
raw = old.read_bytes()
assert sha256(raw).hexdigest() == "6c089c750b161ad2c1ed828e3f38a60fba612aee07d7909b9fba34608c2ddcbe"
text = raw.decode()
parts = re.split(r"(?m)^@@ ([^\n]+)\n", user_insertions.read_text())
assert not parts[0] and len(parts)==17
lines=text.splitlines(keepends=True)
actions={}
for anchor, body in zip(parts[1::2],parts[2::2]):
    hits=[i for i,line in enumerate(lines) if line.startswith(anchor)]
    assert len(hits)==1 and hits[0] not in actions
    actions[hits[0]]=body.strip()+"\n\n"
with out.open("xb") as f:
    f.write("".join(actions.get(n,"")+line for n,line in enumerate(lines)).encode())
