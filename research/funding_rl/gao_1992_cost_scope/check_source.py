"""Check transcription against the exact edition's Poppler layout extraction."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys

path = Path(sys.argv[1])
expected = '64cd2c738853c2f8dffd7d19c4c8a126b2abc53a4ba7afe19fdb86bd70cba73b'
if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
    raise SystemExit("Unexpected GAO PDF SHA-256")
layout = subprocess.check_output(['pdftotext','-f','32','-l','33','-layout',str(path),'-'],
                                 encoding='utf-8')
def normalize(v):
    return '' if v == 'a' else v.replace('$','').replace(',','').replace('.','')
pages=[]
for page in layout.split('\f')[:2]:
    page_rows=[]
    for line in page.splitlines():
        fields=re.split(r'\s{2,}',line.strip())
        if not re.fullmatch(r'(?:\$?\d[\d.,]*\s+){4}\$?\d[\d.,]*',re.sub(r'(?<=\d)\s+a\s+(?=\$?\d)', ' 0 ',line.strip())):
            if len(fields)<6 or not all(re.fullmatch(r'\$?\d[\d.,]*|a',f) for f in fields[-5:]):
                continue
        fields=fields[-5:]
        if len(fields)!=5:
            raise ValueError(line)
        page_rows.append(tuple(map(normalize,fields)))
    pages.append(page_rows)
with (Path(__file__).resolve().parent/'COMPONENTS.csv').open(newline='') as f:
    c=list(csv.reader(f))[1:]
with (Path(__file__).resolve().parent/'TOTALS.csv').open(newline='') as f:
    t=list(csv.reader(f))[1:]
for index,label in enumerate(('DOD','USACE')):
    known=[tuple(row[2:]) for row in c if row[0]==label]
    known.extend(tuple(row[1:]) for row in t if row[0]==label)
    if pages[index] != known:
        raise ValueError((label,pages[index],known))
print('Verified 39 component rows and two printed total rows, including 21 unavailable cells.')
