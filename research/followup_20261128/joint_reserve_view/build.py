import csv, hashlib, json, sys
from fractions import Fraction
from pathlib import Path

pins={'policies.csv':'2bba241789db983359dae8a4bc19b18bdb56c9182d77ce351fb6fe4eacf3480a',
      'selection.csv':'128e8b6ebd09ee0da782a13f534bea0e994ea75cb03d70cfc623ba2f82d909f9'}
src=Path(sys.argv[1]); out=Path(sys.argv[2])
records={}
for file,digest in pins.items():
    raw=(src/file).read_bytes()
    if hashlib.sha256(raw).hexdigest()!=digest:
        raise ValueError(f'pinned source digest mismatch: {file}')
    records[file]=list(csv.reader(raw.decode('ascii').splitlines()))[1:]
pol=records['policies.csv']; sel=records['selection.csv']
assert len(pol)==315 and len(sel)==57
data=[[[int(Fraction(r[0])*40),*map(int,r[1:8]),*r[8:]] for r in pol],sel]
template=Path(__file__).with_name('viewer.in.html').read_text()
assert template.count('@@ARCHIVE@@')==1
out.write_text(template.replace('@@ARCHIVE@@', json.dumps(data,separators=(',',':'))),encoding='utf-8')
