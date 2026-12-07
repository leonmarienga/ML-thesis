"""Read both archives independently and verify closed membership and scientific scope."""
from collections import Counter
from hashlib import sha1,sha256
import json
from pathlib import Path,PurePosixPath
from sys import argv
from zipfile import ZipFile

old,new=map(Path,argv[1:])
H=lambda b:sha256(b).hexdigest()
assert H(old.read_bytes())=="cf7507548b7b7db49fd527b1aa9bbbfb3dc4f24cb7d026e7ef8a82c143a24541"
def read(path):
    with ZipFile(path) as z:
        assert z.testzip() is None
        names=z.namelist()
        assert len(names)==len(set(names))
        for n in names:
            p=PurePosixPath(n)
            assert not p.is_absolute() and ".." not in p.parts and str(p)==n
        d={n:z.read(n) for n in names}
    rows=[s.split("  ",1) for s in d.pop("SHA256SUMS").decode().splitlines()]
    assert len(rows)==len(d) and {n for _,n in rows}==set(d)
    for h,n in rows: assert H(d[n])==h,n
    return d
a,b=read(old),read(new)
assert len(a)==380 and len(b)==405
kept={n for n in a.keys()&b.keys() if a[n]==b[n]}
gone=a.keys()-b.keys()
assert gone=={"Thesis_Warning_Clock_And_Gauge_Evidence.docx","Thesis_Warning_Clock_And_Gauge_Evidence.pdf"}
changed=(a.keys()&b.keys())-kept
assert changed=={"Manuscript_Source.md","READ_FIRST.txt","format-receipt.json","reading-copy.html","reader-build/README.txt","replay-portable.py","THESIS_COMPLETION_CHECKLIST.md"}
protected={n for n in a if n.startswith(("viewer-","prototype-rq5.","appendix-s/","appendix-t/","appendix-u/","appendix-v/"))}
assert len(protected)==182 and protected<=kept and len(kept)==371
demos=[n for n in protected if n.endswith(".html") and "/" not in n]
assert len(demos)==6,demos
executed=[n for n in protected if n.endswith(".ipynb") and "executed" in n.lower()]
assert len(executed)==4,executed
d=b["provenance/gauge-and-allocation/SOURCE_INDEX.tsv"].decode().splitlines()
assert len(d)==6
for row in d[1:]:
    name,commit,path,blob=row.split("\t")
    data=b["provenance/gauge-and-allocation/"+name+".md"]
    assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==blob
assert b["sampling-revision/parent.md"]==a["Manuscript_Source.md"]
assert b["sampling-revision/replay-parent.py"]==a["replay-portable.py"]
r=json.loads(b["format-receipt.json"])
stem="Thesis_Gauge_Sampling_And_Allocation_Objectives"
assert H(b[stem+".docx"])==r["word_sha256"] and H(b[stem+".pdf"])==r["pdf_sha256"]
assert r["pages"]==65
assert H(b["reading-copy.html"])==json.loads(b["reader-build/BUILD.json"])["html_sha256"]
assert b"143 reserved FY2025" in b["Manuscript_Source.md"]
assert b"91.01%" in b["Manuscript_Source.md"]
print(json.dumps(dict(
    archive_sha256=H(new.read_bytes()),previous_unchanged=len(kept),protected=len(protected),
    demos=sorted(demos),executed_notebooks=sorted(executed),new_sources=5,replaced=sorted(changed),
    removed=sorted(gone),new=len(b.keys()-a.keys()),checked_members=len(b)),indent=2,sort_keys=True))
