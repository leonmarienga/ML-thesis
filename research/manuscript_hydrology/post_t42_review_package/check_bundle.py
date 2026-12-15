from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import os
import subprocess
import sys
from playwright.sync_api import sync_playwright

archive,nb_python,exe=map(Path,sys.argv[1:])
nb_python=Path(os.path.abspath(nb_python)); exe=exe.resolve()
with TemporaryDirectory() as t:
    stage=Path(t)
    with ZipFile(archive) as z:
        assert z.testzip() is None
        names=z.namelist()
        assert len(names)==len(set(names))==64
        assert all(not Path(n).is_absolute() and '..' not in Path(n).parts for n in names)
        z.extractall(stage)
    targets=set()
    for line in (stage/'SHA256SUMS').read_text().splitlines():
        h,n=line.split('  ',1)
        assert sha256((stage/n).read_bytes()).hexdigest()==h,n
        targets.add(n)
    assert targets==set(names)-{'SHA256SUMS'}
    nb=stage/'notebook'
    out=subprocess.check_output([str(nb_python),'-I','-B','-Xfrozen_modules=off','build.py','--check'],cwd=nb)
    assert out==(nb/'TRANSCRIPT.txt').read_bytes()
    subprocess.check_output([sys.executable,'-BI','check.py','EXAMPLE.json'],cwd=stage/'prototype')
    env={**os.environ,'CHROMIUM_PATH':str(exe)}
    out=subprocess.check_output([sys.executable,'-BI',str(stage/'supplement/verify_stage.py'),str(stage/'evidence')],env=env)
    assert out==(stage/'supplement/REPLAY.json').read_bytes()
    checked=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=str(exe),args=['--no-sandbox'])
        for wid in (390,1180):
            pg=browser.new_page(viewport={'width':wid,'height':850},offline=True)
            errors=[]; requests=[]
            pg.on('pageerror',lambda e:errors.append(str(e)))
            pg.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
            for file in ('START_HERE.html','prototype/viewer.html','evidence/research/prototype/migori_evidence_panel/index.html'):
                pg.goto((stage/file).as_uri())
                assert pg.locator('h1').first.is_visible()
                if file=='START_HERE.html':
                    assert pg.get_by_role('link',name='Read the 95-page PDF').is_visible()
                    assert pg.evaluate('document.documentElement.scrollWidth===innerWidth')
                if file.endswith('index.html'):
                    assert 'Unavailable' in pg.locator('#claims').inner_text()
                checked.append([wid,file])
            assert not errors and not requests,(errors,requests)
            pg.close()
        browser.close()
print(json.dumps({'archive_sha256':sha256(archive.read_bytes()).hexdigest(),'payload_hashes_verified':len(targets),
                  'notebook_transcript':'matched','receipt_viewer_json':'replayed','staged_supplement':'replayed',
                  'offline_html_entry_checks':checked},indent=2,sort_keys=True))
