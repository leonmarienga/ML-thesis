"""Add the separately versioned T32 manuscript sections to the exact T31 source."""
from csv import DictReader
from hashlib import sha1, sha256
from pathlib import Path
import re
import sys

HERE=Path(__file__).parent.resolve()
PARENT="0680e8759a00b4f9914db885abd3f12d1a096bff4400c3ec96e595af1798779a"
anchors={
    "abstract":"## Abstract",
    "introduction":"## Chapter 1 Introduction",
    "results":"## Chapter 4 Results",
    "discussion":"## Chapter 5 Discussion and limitations",
    "conclusion":"## Chapter 6 Conclusion",
    "references":"## References",
}
src,stage,out=map(Path,sys.argv[1:])
original=src.read_bytes()
if sha256(original).hexdigest()!=PARENT:
    raise SystemExit("Unpinned parent")
text=original.decode("utf8")
with (HERE/"EVIDENCE.tsv").open() as f:
    for r in DictReader(f,delimiter="\t"):
        report=(stage/(r["key"]+".md")).read_bytes()
        blob=sha1(b"blob "+str(len(report)).encode()+b"\0"+report).hexdigest()
        if blob!=r["git_blob"]:
            raise SystemExit("Unpinned evidence: "+r["key"])
parts=re.split(r"^@@ ([a-z]+)\n",(HERE/"insertions.md").read_text(),flags=re.M)
assert not parts[0].strip()
assert tuple(parts[1::2])==tuple(anchors)
with (HERE/"EVIDENCE.tsv").open() as f:
    refs={r["key"]:f'https://github.com/leonmarienga/ML-thesis/blob/{r["commit"]}/{r["path"]}'
          for r in DictReader(f,delimiter="\t")}
for key,body in zip(parts[1::2],parts[2::2],strict=True):
    body=re.sub(r"\{\{([a-z]+)\}\}",lambda m:refs[m[1]],body).strip()
    needle="\n"+anchors[key]+"\n"
    if text.count(needle)!=1:
        raise SystemExit("Ambiguous insertion anchor: "+key)
    text=text.replace(needle,"\n"+body+"\n\n"+anchors[key]+"\n",1)
out.write_bytes(text.encode("utf8"))
