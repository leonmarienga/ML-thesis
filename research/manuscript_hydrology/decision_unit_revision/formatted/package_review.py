"""Make the review archive using byte-pinned inputs and canonical ZIP metadata."""
import io
import json
from hashlib import sha256
from pathlib import Path, PurePosixPath
import sys
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

def digest(raw):
    return sha256(raw).hexdigest()

def expect(raw, pin):
    if digest(raw)!=pin:
        raise ValueError("Input digest mismatch: "+pin)
    return raw

def members(archive):
    with ZipFile(io.BytesIO(archive)) as z:
        files={}
        for info in z.infolist():
            key=info.filename
            p=PurePosixPath(key)
            if (p.is_absolute() or '"' in key or '\\' in key or '\n' in key
                    or p.as_posix()!=key or '..' in p.parts or key in files or info.is_dir()):
                raise ValueError("Unsafe or duplicate archive path")
            files[key]=z.read(info)
    return files

def verify_manifest(group):
    expected={}
    for line in group["SHA256SUMS"].decode().splitlines():
        pin,path=line.split("  ",1)
        if path in expected: raise ValueError("Duplicate manifest path")
        expected[path]=pin
    assert set(expected)==set(group)-{"SHA256SUMS"}
    assert all(digest(group[path])==pin for path,pin in expected.items())

def build(prior, work, notebook, html, warning, out):
    group=members(expect(prior.read_bytes(),"54a92663b17342a431027e78aa6967c376132ebd6ee64e6f180f2febfab463fa"))
    verify_manifest(group)
    for name in ("Archive_and_Dependency_Revision.docx","Archive_and_Dependency_Revision.pdf",
                 "READ_FIRST.txt","SHA256SUMS","format-receipt.json"):
        del group[name]
    assert len(group)==114
    review=(work/"format.json").read_bytes()
    receipt=json.loads(review)
    assert receipt["pages"]==52 and receipt["table_p1_page"]==52
    additions={
        "Decision_Unit_Revision.docx":expect((work/"compact.docx").read_bytes(),receipt["word_sha256"]),
        "Decision_Unit_Revision.pdf":expect((work/"second"/"compact.pdf").read_bytes(),receipt["pdf_sha256"]),
        "READ_FIRST.txt":(work/"READ_FIRST.txt").read_bytes(), "format-receipt.json":review,
        "reading-copy.html":expect(html.read_bytes(),"d9973ef1c6fafb08b9508c4c87b1a70735d0d8c6bc520b205080900f36ff93d5"),
        "viewer-joplin-evidence.html":expect(warning.read_bytes(),"0a2ba3abf67ee245b50659d73b7b4973911bf72c8d8dd014bff585d2ba153522"),
    }
    nb=members(expect(notebook.read_bytes(),"0740dcdbdbf596385e741c87b0539481ee29520aa2f3ea3ee894fe4c4e5f6398"))
    assert len(nb)==12
    additions.update({"appendix-p/"+k:v for k,v in nb.items()})
    assert not (set(group)&set(additions))
    group.update(additions)
    group["SHA256SUMS"]="".join(f"{digest(v)}  {k}\n" for k,v in sorted(group.items())).encode()
    verify_manifest(group)
    with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
        for key,raw in sorted(group.items()):
            info=ZipInfo(key,date_time=(2026,12,3,0,0,0))
            info.compress_type=ZIP_DEFLATED
            info.external_attr=0o100644 << 16
            z.writestr(info,raw,compresslevel=9)
    assert members(out.read_bytes())==group
    return dict(members=len(group),hashes=len(group)-1,prior_members_unchanged=114,bytes=out.stat().st_size,sha256=digest(out.read_bytes()))

if __name__=="__main__":
    print(json.dumps(build(*map(Path,sys.argv[1:])),indent=2))
