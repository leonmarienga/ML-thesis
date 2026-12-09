"""Create a deterministic, non-destructive successor to Joint Baseline."""
from hashlib import sha256,sha1
import json,stat,sys
from pathlib import Path,PurePosixPath as P
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
H=lambda b:sha256(b).hexdigest()
def blob(b):return sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
old,stage,pins,out=map(Path,sys.argv[1:])
assert H(old.read_bytes())=='bd37e29ee15be3701990ac3b857e92c1eb77e4235d819d337e2fa694afe22d19'
with ZipFile(old) as z:
    assert len(set(z.namelist()))==len(z.namelist())==553 and z.testzip() is None
    base={n:z.read(n) for n in z.namelist()}
prev={n:h for h,n in (l.split('  ',1) for l in base.pop('SHA256SUMS').decode().splitlines())}
assert base.keys()==prev.keys() and all(H(base[n])==h for n,h in prev.items())
declared={n:h for h,n in (l.split('  ',1) for l in pins.read_text().splitlines())}
roster={p.relative_to(stage).as_posix() for p in stage.rglob('*') if p.is_file() or p.is_symlink()}
assert roster==declared.keys() and roster&base.keys()=={'READ_FIRST.txt'}
files=dict(base)
for n,h in declared.items():
    p=P(n); assert not p.is_absolute() and '..' not in p.parts and chr(92) not in n
    f=stage/n
    assert f.is_file() and not f.is_symlink() and all(not v.is_symlink() for v in f.parents)
    b=f.read_bytes(); assert H(b)==h,n
    files[n]=b
art='evidence-admissibility/'
receipt=json.loads(files[art+'format-receipt.json'])
assert H(files[art+'GIT_PINS.tsv'])=='5983c828e006361918781ecfec540a5e34a5477d125b359ca7f97db29ff6ce8a'
assert receipt['word_sha']=='d67f51d64f11616bf0f8920b4b28349baa95170ad859807b835b5cf4fdb0a442'
assert receipt['pdf_sha']=='f06366191d7307ca5579c17f8a8fa1fb1a20bbce370a430873f991955136aadf'
assert H(files[art+'Thesis_Evidence_Admissibility_Revision.docx'])==receipt['word_sha']
assert H(files[art+'Thesis_Evidence_Admissibility_Revision.pdf'])==receipt['pdf_sha'] and receipt['pages']==75
assert H(files[art+'Manuscript_Source.md'])=='620488c272bbe25f9cf310612290e9e274d544fa4fa8d9d1e0160d48627b2e52'
assert H(files[art+'reading-copy.html'])=='dd49e9ad7b01c51c2d632b5abf017184e6f567287422266a087223b47f080971'
assert blob(files[art+'THESIS_COMPLETION_CHECKLIST.md'])=='e586a7e50830a07c96f3bb89188301e0114e62ed'
gitpins=[line.split('\t') for line in files[art+'GIT_PINS.tsv'].decode().splitlines()]
assert len(gitpins)==47 and len({z[1] for z in gitpins})==47
assert all(blob(files['evidence/'+n])==h for h,n,_ in gitpins)
assert [n for n in base if base[n]!=files[n]]==['READ_FIRST.txt']
files['SHA256SUMS']=''.join(f'{H(b)}  {n}\n' for n,b in sorted(files.items())).encode()
with ZipFile(out,'x',compression=ZIP_DEFLATED,compresslevel=9) as z:
    for n,b in sorted(files.items()):
        i=ZipInfo(n,(2026,12,9,0,0,0));i.create_system=3
        i.external_attr=(stat.S_IFREG|0o644)<<16
        z.writestr(i,b,compress_type=ZIP_DEFLATED,compresslevel=9)
print(json.dumps(dict(sha256=H(out.read_bytes()),bytes=out.stat().st_size,payloads=len(files)-1,
                      inherited=len(base),unchanged=len(base)-1,stage_paths=len(roster)),sort_keys=True))
