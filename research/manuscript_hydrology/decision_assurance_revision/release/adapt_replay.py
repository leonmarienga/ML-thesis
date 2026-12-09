"""Extend the exact previous nine-edition replay to ten editions."""
from hashlib import sha256
from pathlib import Path
from sys import argv

prior, target=map(Path,argv[1:])
raw=prior.read_bytes()
assert sha256(raw).hexdigest()=="a40a4f5d407006f9eeb107937eb0f30d2eba265c0465deb1e4e363f215c3eb5a"
text=raw.decode()
assert text.count('root/"Manuscript_Source.md"')==1
text=text.replace('root/"Manuscript_Source.md"','root/"decision-assurance"/"parent.md"')
text=text.replace("all nine source revisions","all ten source revisions",1)
text+='''
    a=root/"decision-assurance"
    target,golden,via=Path(d)/"assurance.md",root/"Manuscript_Source.md",Path(d)/"assurance-patch.md"
    runner(a/"build.py",a/"parent.md",a/"INSERTIONS.md",target)
    subprocess.run(["patch","--batch","--forward","--fuzz=0","-o",str(via),str(a/"parent.md"),
                    str(a/"DECISION_ASSURANCE.patch")],check=True,stdout=subprocess.DEVNULL)
    assert target.read_bytes()==via.read_bytes()==golden.read_bytes()
    assert runner(a/"verify.py",a/"parent.md",golden)==(a/"CHECK.json").read_text().strip()
    from hashlib import sha1
    pins=(a/"EVIDENCE_PINS.tsv").read_text().splitlines()[1:]
    assert len(pins)==9
    for row in pins:
        name,rev,path,want=row.split("\\t")
        assert path.startswith("research/") and len(rev)==40
        raw=(a/"evidence"/name).read_bytes()
        assert sha1(f"blob {len(raw)}\\0".encode()+raw).hexdigest()==want
    print("Decision Assurance source, independent patch, structure and nine exact reports match.")
'''
with target.open("x",encoding="utf-8") as f:f.write(text)
