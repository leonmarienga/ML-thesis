from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED

prior,doc,pdf,source,locators,stage,out=map(Path,sys.argv[1:])
verify=lambda content,h: sha256(content).hexdigest()==h
assert verify(prior.read_bytes(),'914940c63f1dcebb7f86e3aaf9ed7712ed7d3d31be71a5f15e5e7909ff9c0c79')
d=doc.read_bytes(); p=pdf.read_bytes(); s=source.read_bytes(); nav=json.loads(locators.read_text())
assert verify(d,'b2a58789210b368dc65ca653b6cfbdfac2443bdbbf454b8c50a0410f3ff25574')
assert verify(p,'7931453219243430fe1290f8445e9e296382f1957688658a83d2e3f4fb43fdb0') and verify(p,nav['pdf_sha256'])
assert verify(s,'5e387c57d3bc63ec363287fc5fff1a654a1d0e1179ae6788a4c40ea81abaf43a')
chapter=[(k,v) for k,v in sorted(nav['locators'].items()) if k.startswith('Chapter ')]
assert len(chapter)==6
rows=chapter+list(nav['verified_child_links'].items())+[('Table T42: historical forest band recall',30),('Table T43: new evidence boundaries',53),('References',nav['locators']['References'])]
review=('# Evidence and Timing Revision: page map\n\nOnly for the 95-page PDF. Table T43 continues on page 54.\n\n| Section | PDF page |\n|---|---:|\n'+''.join(f'| {n} | {i} |\n' for n,i in rows)+'\nPDF SHA-256: `'+nav['pdf_sha256']+'`.\n')
here=Path(__file__).resolve().parent
files={'START_HERE.html':(here/'START_HERE.html').read_bytes(),'manuscript/Thesis_T43.docx':d,'manuscript/Thesis_T43.pdf':p,
       'manuscript/Manuscript_Source.md':s,'manuscript/REVIEW_MAP.md':review.encode(),
       'manuscript/LOCATORS.json':locators.read_bytes()}
with ZipFile(prior) as z:
    prev=dict(line.split('  ',1)[::-1] for line in z.read('SHA256SUMS').decode().splitlines())
    for name in sorted(z.namelist()):
        if name.startswith(('notebook/','prototype/')):
            b=z.read(name)
            assert verify(b,prev[name]),name
            files[name]=b
for n in ['manifest.json','REPORT.md','REPLAY.json','verify_stage.py']:
    files['supplement/'+n]=(stage/n).read_bytes()
for entry in json.loads(files['supplement/manifest.json'])['files']:
    n=entry['path']; b=(stage/'staged'/n).read_bytes()
    assert verify(b,entry['sha256'])
    files['evidence/'+n]=b
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        if tag=='a':
            href=dict(attrs)['href']
            assert href in files or href=='SHA256SUMS',href
Links().feed(files['START_HERE.html'].decode())
files['SHA256SUMS']=''.join(sha256(b).hexdigest()+'  '+n+'\n' for n,b in sorted(files.items())).encode()
with ZipFile(out,'x') as z:
    for name,b in sorted(files.items()):
        info=ZipInfo(name,(2026,12,15,0,0,0))
        info.external_attr=0o644<<16
        z.writestr(info,b,compress_type=ZIP_DEFLATED,compresslevel=9)
print(json.dumps({'archive_sha256':sha256(out.read_bytes()).hexdigest(),'bytes':out.stat().st_size,
                  'archive_members':len(files),'payload_files':len(files)-1,'prior_nested_editions_repacked':False},
                 sort_keys=True,indent=2))
