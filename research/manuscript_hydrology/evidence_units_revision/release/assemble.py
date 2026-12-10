"""Build a deterministic successor ZIP from an exact predecessor and a verified overlay."""
import hashlib
from pathlib import Path, PurePosixPath
import stat
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

PARENT='0121ef26bf78d63d9ead365437fdc3e907ace5a3794a6df8c0cddfe2298a5fed'
INDEX={'READ_FIRST.txt','SHA256SUMS','THESIS_COMPLETION_CHECKLIST.md'}
KNOWN={
'READ_FIRST.txt':'d10136e0f0975ad977482d18bdb730119e22503fbc5db7f085e39251bfdd9a77',
'evidence-units/replay.sh':'b06f68421dc0f23ba9f4a93c7f397de3cccc7ad6550b2e268d9ab0a180196b57',
'evidence-units/Manuscript_Source.md':'eedf2d4569f060f72f4b9471955854ab1d033b340b92d06b6ac3e87c672e9600',
'evidence-units/reading-copy.html':'6ad42a0a3bb681d1ce127670fe0d9fef7d41869c47d1541bf8111ddbd6d77f99',
'evidence-units/Thesis_Evidence_Units_and_Validation.docx':'cc174de223de79711a3271506bc6478e2e8b27f969b7dbb14c259f20e43d992e',
'evidence-units/Thesis_Evidence_Units_and_Validation.pdf':'e8f7a7458ad254d0ef4215ffa3a507d389446a71c6760f103904c455f2a20e32',
}
def sha(b):return hashlib.sha256(b).hexdigest()
def git(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def need(ok,msg):
    if not ok:raise ValueError(msg)
def safe(n):
    p=PurePosixPath(n)
    return p.as_posix()==n and not p.is_absolute() and '..' not in p.parts
def main():
    old,overlay,pins,out=map(Path,sys.argv[1:])
    need(sha(old.read_bytes())==PARENT,'Wrong parent ZIP')
    with ZipFile(old) as f:
        infos=f.infolist()
        need(all(safe(i.filename) and not i.is_dir() and stat.S_IFMT(i.external_attr>>16) in (0,stat.S_IFREG) for i in infos),'Unsafe parent')
        a={i.filename:f.read(i) for i in infos}
        need(len(a)==len(infos),'Duplicate parent name')
    manifest={n:h for line in a['SHA256SUMS'].decode().splitlines() for h,n in [line.split('  ',1)]}
    need(manifest=={n:sha(b) for n,b in a.items() if n!='SHA256SUMS'},'Invalid parent hashes')
    b={p.relative_to(overlay).as_posix():p.read_bytes() for p in overlay.rglob('*') if p.is_file()}
    expected={}
    for line in pins.read_text().splitlines():
        oid,_,n=line.split('\t')
        need(n not in expected and git(b[n])==oid,n)
        expected[n]=oid
    expected_names=set(expected)|set(KNOWN)|{'READ_FIRST.txt','evidence-units/GIT_PINS.tsv','evidence-units/replay.sh','evidence-units/stage/INPUTS.tsv'}
    need(len(expected)==40 and set(b)==expected_names,'Unexpected overlay manifest')
    need(b['evidence-units/GIT_PINS.tsv']==pins.read_bytes(),'Wrong bundled pins')
    need(b['evidence-units/stage/INPUTS.tsv']==b['evidence-units/notebook/INPUTS.tsv'],'Wrong notebook stage manifest')
    for n,h in KNOWN.items():need(sha(b[n])==h,n)
    need(set(a)&set(b)==INDEX-{'SHA256SUMS'},'Unexpected inherited overwrite')
    payload={**a,**b}
    for n in INDEX:payload['evidence-units/parent/'+n]=a[n]
    del payload['SHA256SUMS']
    payload['SHA256SUMS']=''.join(f'{sha(data)}  {n}\n' for n,data in sorted(payload.items())).encode()
    with ZipFile(out,'x',compression=ZIP_DEFLATED,compresslevel=9) as z:
        for n,data in sorted(payload.items()):
            entry=ZipInfo(n,(2026,12,10,0,0,0))
            entry.external_attr=(stat.S_IFREG|0o644)<<16
            z.writestr(entry,data,compress_type=ZIP_DEFLATED,compresslevel=9)
    with ZipFile(out) as z:
        need(z.testzip() is None and z.namelist()==sorted(payload),'Archive CRC/path mismatch')
        need(all(z.read(n)==v for n,v in payload.items()),'Roundtrip mismatch')
    print(f'{len(payload)-1} checksums; {len(a)-len(INDEX)} inherited paths unchanged; {len(INDEX)} prior indexes archived; {len(payload)-len(a)} new paths; {len(expected)} Git pins')
if __name__=='__main__':main()
