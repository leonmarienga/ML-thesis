"""Add immutable sections to the sealed review source without modifying it."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parent
PARENT = "a182045c731b4d06260db93c7c2b07cc72747cda1c60a074cecf692831a208e7"
BASE = "https://github.com/leonmarienga/ML-thesis/blob/390428cbd1b2e65d123e4f378a51e846a1b69e83"
ANCHORS = {
    "METHODOLOGY.md": "## Chapter 4 Results\n",
    "RESULTS.md": "## Chapter 5 Discussion and limitations\n",
    "DISCUSSION.md": "## Chapter 6 Conclusion\n",
    "CONCLUSION.md": "## References\n",
}
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(parent, evidence, output):
    if digest(parent) != PARENT:
        raise ValueError("parent source revision mismatch")
    pins = [line.split("\t") for line in (ROOT/"EVIDENCE.tsv").read_text().splitlines()]
    if len(pins) != 6 or len({p for _,p in pins}) != 6:
        raise ValueError("wrong evidence roster")
    for h,p in pins:
        if digest(evidence/p) != h:
            raise ValueError("evidence digest mismatch: " + p)
    s = parent.read_text()
    for name,anchor in ANCHORS.items():
        if s.count("\n"+anchor) != 1:
            raise ValueError("anchor count")
        s = s.replace("\n"+anchor, "\n"+(ROOT/name).read_text()+anchor, 1)
    appendix = (ROOT/"APPENDIX.md").read_text().replace("@BASE@", BASE)
    if any(appendix.count(BASE+"/"+p)!=1 for _,p in pins):
        raise ValueError("unpinned table")
    output.write_text(s+appendix)

if __name__=="__main__":
    run(*map(Path,sys.argv[1:]))
