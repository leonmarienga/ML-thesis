"""Build a separately versioned review ZIP from pinned local artifacts."""
import hashlib, io, json, re, sys
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZipInfo
import fitz

base,native,src,nb,target=map(Path,sys.argv[1:])
def h(b): return hashlib.sha256(b).hexdigest()
def safe(s):
    p=PurePosixPath(s)
    assert s and p.as_posix()==s and not p.is_absolute() and '..' not in p.parts and '\\' not in s
    return s
def parse(b):
    x=[line.split('  ',1) for line in b.decode().splitlines()]
    assert len(x)==len({p for _,p in x})
    return {safe(p):s for s,p in x}
def txt(b):return b.decode()
raw=base.read_bytes()
assert h(raw)=='207264c41a61ccf02d495078d39be9f82ce5f051c7a0fbf2d13af69df46cf029'
with ZipFile(io.BytesIO(raw)) as z:
    ns=z.namelist()
    assert len(ns)==len(set(ns))==78
    items={safe(s):z.read(s) for s in ns}
assert parse(items.pop('SHA256SUMS'))=={p:h(b) for p,b in items.items()}
for ext,sha in [('pdf','147ec1b620556008dabb8e7c245a23f7a362c23ede1dd6f6dbb0fc55eb8a7604'),('docx','53a0f6180b69be8199a41a90037087c0557c098c059f9b18b056ad922bac5262')]:
    data=(native/f'Post_W_Review.{ext}').read_bytes()
    assert h(data)==sha
    del items[f'manuscript/Thesis_Appendix_W.{ext}']
    items[f'manuscript/Post_W_Review.{ext}']=data
data=src.read_bytes()
assert h(data)=='75164b8ef436e69ce3df294311cdd0d176bbde5376862d6d83ba685cdace307d'
items['manuscript/Manuscript_Source.md']=data
for p in list(items):
    if p.startswith('notebook/'): del items[p]
pin=(nb/'SHA256SUMS').read_bytes()
for p,sha in parse(pin).items():
    data=(nb/p).read_bytes()
    assert h(data)==sha
    items['notebook/'+p]=data
items['notebook/SHA256SUMS']=pin
page=txt(items['START_HERE.html']).replace('Appendix W Review Revision','Integrated Evidence Review Revision').replace('97-page PDF','98-page PDF').replace('Thesis_Appendix_W.','Post_W_Review.').replace('#page=96','#page=97').replace('(pages 96–97)','(pages 97–98)').replace('T43 and the earlier editions','Appendix W, T43 and the earlier editions')
items['START_HERE.html']=page.encode()
doc=fitz.open(stream=items['manuscript/Post_W_Review.pdf'],filetype='pdf')
old=json.loads(items['manuscript/LOCATORS.json'])
def normalize(s):return ' '.join(re.sub('[–—]','-',s).split())
text=[normalize(p.get_text(sort=True)) for p in doc]
prefixes=list(old['locators'])+list(old['verified_child_links'])+['3.36 Shared deadlines','4.37 Deadline','5.27 Report the constraint','6.7 Reproducibility','Table T42.','Table T43.']
loc={}
for f in prefixes:
    hits=[i for i,s in enumerate(text,1) if i>=4 and normalize(f) in s]
    assert len(hits)==1, (f,hits)
    loc[f]=hits[0]
items['manuscript/LOCATORS.json']=(json.dumps(dict(pdf_sha256=h(items['manuscript/Post_W_Review.pdf']),locators=loc),indent=2,sort_keys=True)+'\n').encode()
items['manuscript/REVIEW_MAP.md']=('# Integrated Evidence Review Revision: page map\n\nOnly for the 98-page PDF.\n\n| Section | PDF page |\n|---|---:|\n'+''.join(f'| {s} | {p} |\n' for s,p in sorted(loc.items(),key=lambda row:row[1]))+'\nPDF SHA-256: `'+h(items['manuscript/Post_W_Review.pdf'])+'`.\n').encode()
target_links=re.findall(r'href="([^"]+)"',page)
assert all(s.split('#')[0] in items or s=='SHA256SUMS' for s in target_links)
assert loc['Appendix W Evidence admission']==97
items['SHA256SUMS']=''.join(f'{h(b)}  {s}\n' for s,b in sorted(items.items())).encode()
with ZipFile(target,'w') as z:
    for s,b in sorted(items.items()):
        inf=ZipInfo(s,(2026,12,17,0,0,0))
        inf.create_system=3
        inf.external_attr=0o100644<<16
        z.writestr(inf,b,compress_type=8,compresslevel=9)
print(json.dumps(dict(members=len(items),bytes=target.stat().st_size,sha256=h(target.read_bytes()),page_map_entries=len(loc),landing_targets=len(target_links))))
