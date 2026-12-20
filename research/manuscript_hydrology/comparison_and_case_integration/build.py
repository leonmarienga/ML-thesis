import hashlib, json, sys
from pathlib import Path

original_path, inserts_path, output_path = [Path(p) for p in sys.argv[1:]]
original = original_path.read_bytes()
assert hashlib.sha256(original).hexdigest() == "e98592405f8bcd96fd7498332764b133aa8a0121faf150eb8e7f7f0189031c45"
base = original.decode("utf-8")
patch = json.loads(inserts_path.read_text(encoding="utf-8"))
output = base
for anchor, block in patch.items():
    if output.count(anchor) != 1 or block + anchor in base:
        raise ValueError(f"bad anchor {anchor}")
    output = output.replace(anchor, block + anchor)
inverse = output
for anchor, block in patch.items():
    inverse = inverse.replace(block + anchor, anchor)
assert inverse == base
assert len([x for x in output.splitlines() if x.startswith("## Chapter ")]) == 6
encoded = output.encode("utf-8")
output_path.write_bytes(encoded)
print(f"{len(encoded)} bytes; SHA-256 {hashlib.sha256(encoded).hexdigest()}")
