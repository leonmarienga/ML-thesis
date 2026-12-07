"""Append the sampled-control edition to the previous six-generation replay."""
from pathlib import Path
from sys import argv
from hashlib import sha256
parent,out=map(Path,argv[1:])
raw=parent.read_bytes()
assert sha256(raw).hexdigest()=="0bd0c3d07d97b10daa1584b341008b2ece58195b1b61cac247d1795a152c76af"
s=raw.decode()
assert s.count('root/"Manuscript_Source.md"')==2
s=s.replace('"""Rebuild the manuscript twice and independently check four notebook streams."""',
            '"""Rebuild all seven source revisions and check four archived notebook streams."""',1)
s=s.replace('root/"Manuscript_Source.md"','root/"sampling-revision"/"parent.md"')
s+='''
    a=root/"sampling-revision"
    tgt,golden,patch=Path(d)/"sampled.md",root/"Manuscript_Source.md",Path(d)/"sampled-patch.md"
    runner(a/"build.py",a/"parent.md",tgt,a/"INSERTIONS.md")
    subprocess.run(["patch","--batch","--fuzz=0","-o",str(patch),str(a/"parent.md"),
                    str(a/"SAMPLING_OBJECTIVES.patch")],check=True,stdout=subprocess.DEVNULL)
    assert tgt.read_bytes()==patch.read_bytes()==golden.read_bytes()
    assert runner(a/"verify.py",a/"parent.md",golden,a/"INSERTIONS.md")== (a/"CHECK.json").read_text().strip()
    print("Gauge sampling and allocation source rebuild, patch and structure match.")
'''
with out.open("x") as p:
    p.write(s)
