"""Rebuild the next manuscript source from the exact preceding edition."""
import hashlib
from pathlib import Path
import sys
H = Path(__file__).resolve().parent
BASE = "https://github.com/leonmarienga/ML-thesis/blob/346d71728e7a40d5e72d57d1f8fa574c7d48ee8c"
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

parent,evidence,out = map(Path,sys.argv[1:])
if digest(parent) != "37caa72ec6405fc2f71fd7093f91f3b64efd65f67f2d92f11d73976dbaa87588":
    raise ValueError("parent SHA-256 mismatch")
pins=[line.split("\t") for line in (H/"EVIDENCE.tsv").read_text().splitlines()]
if len(pins)!=12 or len({s for _,s in pins})!=12:
    raise ValueError("evidence roster")
for sha,path in pins:
    if digest(evidence/path)!=sha:
        raise ValueError("evidence SHA-256 mismatch: "+path)
source=parent.read_text()
for file,anchor in (
  ("METHODS","## Chapter 4 Results\n"),
  ("RESULTS","## Chapter 5 Discussion and limitations\n"),
  ("DISCUSSION","## Chapter 6 Conclusion\n"),
  ("CONCLUSION","## References\n")):
    token="\n"+anchor
    if source.count(token)!=1:
        raise ValueError("nonunique insertion anchor")
    source=source.replace(token,"\n"+(H/(file+".md")).read_text()+anchor)
appendix=(H/"APPENDIX.md").read_text().replace("@BASE@",BASE)
for _,path in pins:
    if path.endswith("REPORT.md") and appendix.count(BASE+"/"+path)!=1:
        raise ValueError("unpinned appendix link")
out.write_text(source+appendix)
