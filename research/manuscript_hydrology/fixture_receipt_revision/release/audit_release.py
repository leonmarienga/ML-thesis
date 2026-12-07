"""Read both archives independently and verify closed membership and scientific scope."""
from collections import Counter
from hashlib import sha1,sha256
import json
from pathlib import Path,PurePosixPath
from sys import argv
from zipfile import ZipFile
from stat import S_ISREG

old,new=map(Path,argv[1:])
H=lambda b:sha256(b).hexdigest()
assert H(old.read_bytes())=="59aabcb3dc8b3c013cac2e44040bce69d68d4a31483ea678c1a9c3fc622af24f"
def read(path):
    with ZipFile(path) as z:
        assert z.testzip() is None
        names=z.namelist()
        assert len(names)==len(set(names))
        for n in names:
            p=PurePosixPath(n)
            assert S_ISREG(z.getinfo(n).external_attr>>16) and chr(92) not in n
            assert not p.is_absolute() and ".." not in p.parts and str(p)==n
        d={n:z.read(n) for n in names}
    rows=[s.split("  ",1) for s in d.pop("SHA256SUMS").decode().splitlines()]
    assert len(rows)==len(d) and {n for _,n in rows}==set(d)
    for h,n in rows: assert H(d[n])==h,n
    return d
a,b=read(old),read(new)
assert len(a)==405 and len(b)==431
kept={n for n in a.keys()&b.keys() if a[n]==b[n]}
gone=a.keys()-b.keys()
assert gone=={"Thesis_Gauge_Sampling_And_Allocation_Objectives.docx","Thesis_Gauge_Sampling_And_Allocation_Objectives.pdf"}
changed=(a.keys()&b.keys())-kept
assert changed=={"Manuscript_Source.md","READ_FIRST.txt","format-receipt.json","reading-copy.html","reader-build/README.txt","replay-portable.py","THESIS_COMPLETION_CHECKLIST.md"}
protected={n for n in a if n.startswith(("viewer-","prototype-rq5.","appendix-s/","appendix-t/","appendix-u/","appendix-v/"))}
assert len(protected)==182 and protected<=kept and len(kept)==396
demos=[n for n in protected if n.endswith(".html") and "/" not in n]
assert len(demos)==6,demos
executed=[n for n in protected if n.endswith(".ipynb") and "executed" in n.lower()]
assert len(executed)==4,executed
d=b["fixture-revision/SOURCES.tsv"].decode().splitlines()
assert len(d)==7
for row in d[1:]:
    name,commit,path,blob=row.split("\t")
    data=b["fixture-revision/evidence/"+name]
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==blob
assert b["fixture-revision/parent.md"]==a["Manuscript_Source.md"]
assert b["fixture-revision/replay-parent.py"]==a["replay-portable.py"]
for width, want in [(1180,"afaa15d391da74e9da8723059f7fec354c7cd912f297b744ab13ef562fba4a7f"),
                    (360,"528349af0307de572b5dead364e3f4658439973909a781bb71a963fe1cb0db60")]:
    assert H(b[f"reviewer-exhibit/hybrid-{width}.png"])==want
r=json.loads(b["format-receipt.json"])
stem="Thesis_Reference_Sensitivity_And_Durable_Review"
assert H(b[stem+".docx"])==r["word_sha256"] and H(b[stem+".pdf"])==r["pdf_sha256"]
assert r["pdf_pages_a4"]==67 and r["word_mathematics_exact"]==132
assert H(b["reading-copy.html"])==json.loads(b["reader-build/READER.json"])["html_sha256"]
assert b"143 reserved FY2025" in b["Manuscript_Source.md"]
assert b"91.01%" in b["Manuscript_Source.md"]
print(json.dumps(dict(
    archive_sha256=H(new.read_bytes()),previous_unchanged=len(kept),protected=len(protected),
    demos=sorted(demos),executed_notebooks=sorted(executed),new_sources=6,replaced=sorted(changed),
    removed=sorted(gone),new=len(b.keys()-a.keys()),checked_members=len(b)),indent=2,sort_keys=True))
