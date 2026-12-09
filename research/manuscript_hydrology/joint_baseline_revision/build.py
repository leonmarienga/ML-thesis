"""Build a source-only successor to the Decision Record manuscript."""
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
PARENT = "21bdd5fbc4382b787ae9c3d9125e263bf72eace02781de0f5192bbea713cffc0"
ANCHORS = (
    ("methodology", "## Chapter 4 Results\n"),
    ("results", "## Chapter 5 Discussion and limitations\n"),
    ("discussion", "## Chapter 6 Conclusion\n"),
    ("conclusion", "## References\n"),
)
OLD = "Decision record revision, 9 December 2026 (source draft; not formal submission)"
NEW = "Joint baseline revision, 9 December 2026 (source draft; not formal submission)"

def sha(b):
    return hashlib.sha256(b).hexdigest()

def transform(parent):
    if sha(parent) != PARENT:
        raise ValueError("not the verified Decision Record parent")
    text = parent.decode()
    assert text.count(OLD) == 1
    out = text.replace(OLD, NEW, 1)
    edits = []
    for name, anchor in ANCHORS:
        insert = (ROOT/(name+".md")).read_text().rstrip()+"\n\n"
        assert out.count(anchor) == 1 and insert not in out
        out = out.replace(anchor, insert+anchor, 1)
        edits.append((insert, anchor))
    restored = out.replace(NEW, OLD, 1)
    for insert,anchor in reversed(edits):
        assert restored.count(insert+anchor)==1
        restored=restored.replace(insert+anchor,anchor,1)
    assert restored.encode() == parent
    return out.encode()

if __name__=="__main__":
    result=transform(Path(sys.argv[1]).read_bytes())
    Path(sys.argv[2]).write_bytes(result)
    print(sha(result))
