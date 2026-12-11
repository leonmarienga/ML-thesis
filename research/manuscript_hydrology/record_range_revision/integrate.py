"""Build the T33 source from a pinned T32 text and verified reports."""
from csv import DictReader
from hashlib import sha1, sha256
from pathlib import Path
import re
import sys

HERE=Path(__file__).resolve().parent
PARENT="b17b51b73aa99dda8a31d016edc07ab27fb9acb2039c12580ac691cdf64ea3ab"
ANCHORS={
    "index":"## Chapter 1 Introduction",
    "methods":"## Chapter 4 Results",
    "results":"## Chapter 5 Discussion and limitations",
    "discussion":"## Chapter 6 Conclusion",
    "conclusion":"## References",
}
src,stage,out=map(Path,sys.argv[1:])
original=src.read_bytes()
if sha256(original).hexdigest()!=PARENT:
    raise SystemExit("Unpinned parent")
refs={}
with (HERE/"EVIDENCE.tsv").open() as f:
    for r in DictReader(f,delimiter="\t"):
        key=r["key"]
        data=(stage/(key+".md")).read_bytes()
        if sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()!=r["git_blob"]:
            raise SystemExit("Unpinned evidence: "+key)
        if key in refs:
            raise SystemExit("Duplicate evidence key: "+key)
        refs[key]=f'https://github.com/leonmarienga/ML-thesis/blob/{r["commit"]}/{r["path"]}'
src=original.decode("utf8")
parts=re.split(r"^@@ ([a-z]+)\n",(HERE/"insertions.md").read_text(),flags=re.M)
assert not parts[0].strip() and tuple(parts[1::2])==tuple(ANCHORS)
assert sorted(re.findall(r"\{\{([a-z]+)\}\}", "".join(parts[2::2])))==sorted(refs)
for key,body in zip(parts[1::2],parts[2::2],strict=True):
    body=re.sub(r"\{\{([a-z]+)\}\}",lambda m:refs[m[1]],body).strip()
    anchor="\n"+ANCHORS[key]+"\n"
    if src.count(anchor)!=1:
        raise SystemExit("Invalid anchor: "+key)
    src=src.replace(anchor,"\n"+body+"\n\n"+ANCHORS[key]+"\n",1)
out.write_bytes(src.encode("utf8"))
