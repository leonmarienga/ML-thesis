from hashlib import sha256
from pathlib import Path
from sys import argv
parent,out=map(Path,argv[1:])
raw=parent.read_bytes()
assert sha256(raw).hexdigest()=="05eb039233932ef8506ee2b710f8bc56e4137c7760f0f6577958892517bea550"
text=raw.decode()
key='root/"Manuscript_Source.md"'
assert text.count(key)==1
text=text.replace(key,'root/"fixture-revision"/"parent.md"')
text=text.replace("all seven source revisions","all eight source revisions",1)
text+='''
    a=root/"fixture-revision"
    golden=root/"Manuscript_Source.md"
    target,patch=Path(d)/"fixture.md",Path(d)/"fixture-patch.md"
    runner(a/"build.py",a/"parent.md",a/"INSERTIONS.md",target)
    subprocess.run(["patch","--batch","--fuzz=0","-o",str(patch),str(a/"parent.md"),
                   str(a/"FIXTURE_RECEIPTS.patch")],check=True,stdout=subprocess.DEVNULL)
    assert target.read_bytes()==patch.read_bytes()==golden.read_bytes()
    assert runner(a/"verify.py",a/"parent.md",golden,a/"INSERTIONS.md",a/"SOURCES.tsv",
                  a/"evidence")== (a/"CHECK.json").read_text().strip()
    print("Reference sensitivity and durable review source, patch and six receipts match.")
'''
with out.open("x",encoding="utf-8") as f: f.write(text)
