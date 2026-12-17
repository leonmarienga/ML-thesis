import csv, hashlib, json
from pathlib import Path
p=Path(__file__).resolve().parent
b=(p/'CLOCKS.csv').read_bytes()
digest='8d42d445f4005e37e449fe06ea32409d9960523ac4e2075a0c4a26ebf986594d'
if hashlib.sha256(b).hexdigest()!=digest: raise SystemExit('Pinned source ledger mismatch')
rows=list(csv.DictReader(b.decode().splitlines()))
assert len(rows)==9 and all(r['url'].startswith('https://') for r in rows)
source={'commit':'af7b3b4d2d339d655ab0a1666719a6f14c8d28dd','sha256':digest,'records':rows}
data=json.dumps(source,ensure_ascii=True).replace('<','\\u003c')
template=(p/'viewer.template.html').read_text()
assert template.count('__SOURCE__')==1
(p/'index.html').write_text(template.replace('__SOURCE__',data))
