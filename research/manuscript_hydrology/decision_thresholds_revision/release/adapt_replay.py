"""Advance the verified portable replay without changing its prior checks."""
from hashlib import sha256
from pathlib import Path
from sys import argv

prior, out = map(Path, argv[1:])
raw = prior.read_bytes()
assert sha256(raw).hexdigest()=="73cb8ac58c299376afaa77fe7a8773f78d22b37f6950f65368286667ff81cbde"
s = raw.decode()
marker = 'root/"Manuscript_Source.md"'
assert s.count(marker)==1 and s.count("all eight source revisions")==1
s = s.replace(marker, 'root/"thresholds-revision"/"parent.md"')
s = s.replace("all eight source revisions", "all nine source revisions")
s += '''
    a=root/"thresholds-revision"
    target,golden=Path(d)/"thresholds.md",root/"Manuscript_Source.md"
    runner(a/"build.py",a/"parent.md",a/"INSERTIONS.md",target)
    assert target.read_bytes()==golden.read_bytes()
    assert runner(a/"verify.py",a/"parent.md",golden,a/"EVIDENCE_THRESHOLDS.patch",
                  a/"SOURCES.tsv",a/"evidence")== (a/"CHECK.json").read_text().strip()
    print("Evidence thresholds source, reversible zero-fuzz patch and seven receipts match.")
'''
with out.open("x", encoding="utf-8") as f:
    f.write(s)
