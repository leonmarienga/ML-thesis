"""Deterministically embed the exact thesis fixture in the offline viewer."""
import hashlib
import json
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
src=Path(sys.argv[1])
out=Path(sys.argv[2])
payload=src.read_bytes()
expected_git="bc7021063e93824219cc6d122a16d40359169b8f"
if hashlib.sha1(f"blob {len(payload)}\0".encode()+payload).hexdigest()!=expected_git:
    raise SystemExit("fixture does not match the pinned Git blob")
parsed=json.loads(payload)
if set(parsed["cells"])!={f"{n}:{e}" for n in range(6,13) for e in range(3)}:
    raise SystemExit("fixture cell keys differ")
html=(here/"viewer.template.html").read_text().replace("@@FIXTURE@@",payload.decode().replace("<","\\u003c")).replace("@@SHA@@",hashlib.sha256(payload).hexdigest())
out.write_bytes(html.encode())
