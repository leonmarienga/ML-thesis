"""Crosswalk check; read only the exact released PDF and use Poppler text extraction."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

markers=json.loads(Path(__file__).with_name('markers.json').read_text())
with zipfile.ZipFile(sys.argv[1]) as archive:
    pdf=archive.read('manuscript/Thesis_T43.pdf')
digest=hashlib.sha256(pdf).hexdigest()
assert digest=='7931453219243430fe1290f8445e9e296382f1957688658a83d2e3f4fb43fdb0',digest
with tempfile.TemporaryDirectory() as tmp:
    f=Path(tmp)/'release.pdf'
    f.write_bytes(pdf)
    text=subprocess.check_output(['pdftotext','-layout',str(f),'-'],text=True)
pages=text.rstrip('\f').split('\f')
assert len(pages)==95,len(pages)
for num,tests in markers.items():
    page=' '.join(pages[int(num)-1].split())
    for marker in tests:
        assert marker in page,(num,marker)
print(f'{digest}: {sum(map(len,markers.values()))} text markers across {len(markers)} PDF pages; 95 pages total.')
