"""Independently check archive members, version boundary and evidence pins."""
from hashlib import sha1,sha256
import json
from pathlib import PurePosixPath,Path
from stat import S_ISREG
from sys import argv
from zipfile import ZipFile
H=lambda b:sha256(b).hexdigest()
old,new=map(Path,argv[1:])

def read(path,stamp,count):
    with ZipFile(path) as z:
        assert z.testzip() is None
        names=z.namelist()
        assert len(names)==len(set(names))==count and names==sorted(names)
        for n in names:
            x=z.getinfo(n); p=PurePosixPath(n)
            assert S_ISREG(x.external_attr>>16) and x.date_time==stamp and str(p)==n
            assert not p.is_absolute() and ".." not in p.parts and chr(92) not in n
        files={n:z.read(n) for n in names}
    manifest=[line.split("  ",1) for line in files.pop("SHA256SUMS").decode().splitlines()]
    assert len(manifest)==len(files) and {n for _,n in manifest}==files.keys()
    assert all(H(files[n])==h for h,n in manifest)
    return files

a=read(old,(2026,12,8,0,0,0),467)
b=read(new,(2026,12,9,0,0,0),509)
r="decision-assurance/"
retired={"Thesis_Evidence_Thresholds_Revision"+s for s in (".docx",".pdf")}
assert a.keys()-b.keys()==retired
diff={n for n in a.keys()&b.keys() if a[n]!=b[n]}
assert diff=={"Manuscript_Source.md","reading-copy.html","READ_FIRST.txt","format-receipt.json",
              "THESIS_COMPLETION_CHECKLIST.md","replay-portable.py","reader-build/README.txt","demo-checks/README.txt"}
extra=b.keys()-a.keys(); stem="Thesis_Decision_Assurance_Revision"
assert len(extra)==44 and {n for n in extra if not n.startswith(r)}=={stem+".docx",stem+".pdf"}
keep={n for n in a.keys()&b.keys() if a[n]==b[n]}
protected={n for n in a if n.startswith(("viewer-","prototype-rq5.","appendix-s/","appendix-t/","appendix-u/","appendix-v/"))}
demos=sorted(n for n in protected if n.endswith(".html") and "/" not in n)
notebooks=sorted(n for n in protected if n.endswith(".ipynb") and "executed" in n.lower())
assert len(protected)==182 and protected<=keep and len(keep)==456 and len(demos)==6 and len(notebooks)==4
assert b[r+"parent.md"]==a["Manuscript_Source.md"] and b[r+"prior-replay.py"]==a["replay-portable.py"]
assert H(b["Manuscript_Source.md"])=="08f43bc16b1734476dd3c2e521b140e2fc7e77da169e4b4959a354b35c576b81"
fmt=json.loads(b["format-receipt.json"])
assert H(b[stem+".docx"])==fmt["word_sha256"] and H(b[stem+".pdf"])==fmt["pdf_sha256"] and fmt["pages"]==70
assert b"830 correct classifications in 912 cases (91.01%)" in b["Manuscript_Source.md"]
assert b"All 143 reserved FY2025 outcomes remain unopened." in b["Manuscript_Source.md"]
assert H(b["reading-copy.html"])==json.loads(b[r+"reader/CONTENT.json"])["html_sha256"]
pins=[line.split("\t") for line in b[r+"EVIDENCE_PINS.tsv"].decode().splitlines()[1:]]
refs=[line.split("\t")[:2] for line in b[r+"RECEIPTS.tsv"].decode().splitlines()[1:]]
assert len(pins)==9 and [(commit,path) for _,commit,path,_ in pins]==[tuple(x) for x in refs]
for n,commit,p,want in pins:
    raw=b[r+"evidence/"+n]
    assert len(commit)==40 and sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==want
print(json.dumps(dict(sha256=H(new.read_bytes()),payloads=len(b),inherited_unchanged=len(keep),protected=len(protected),
      exact_report_receipts=len(pins),demos=demos,notebooks=notebooks),indent=2,sort_keys=True))
