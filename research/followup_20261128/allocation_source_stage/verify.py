"""Verify the staged tree without accessing Git or the public Internet."""
import hashlib, json, sys
from pathlib import Path
from xml.etree import ElementTree

root=Path(sys.argv[1])
manifest=json.loads((root/"source_manifest.json").read_text())
expected=json.loads(Path(sys.argv[2]).read_text())
assert manifest==expected
hash_=lambda b:hashlib.sha256(b).hexdigest()
m=(root/"THESIS_ALLOCATION_STAGED.md").read_bytes()
assert hash_(m)==manifest["staged_markdown_sha256"]
assert b"[FIGURE:transport]" not in m
assert m.count(b"## Chapter ")==6
assert all(f"## Appendix {letter} ".encode() in m for letter in "ABCDEF")
listed=set()
for r in manifest["relative_dependencies"]:
    p=r["path"]
    assert p not in listed
    listed.add(p)
    b=(root/p).read_bytes()
    assert len(b)==r["size"] and hash_(b)==r["sha256"]
    if p in manifest["image_paths"]:
        if p.endswith(".png"):
            assert b.startswith(b"\x89PNG\r\n\x1a\n")
        elif p.endswith(".svg"):
            assert ElementTree.fromstring(b).tag=="{http://www.w3.org/2000/svg}svg"
        else:
            raise ValueError("Unrecognized figure type")
all_files={p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
assert all_files==listed|{"source_manifest.json","THESIS_ALLOCATION_STAGED.md"}
assert len(listed)==26 and len(manifest["image_paths"])==11
print("Verified 26 staged dependencies, 11 figure files, and the exact six-chapter source digest.")
