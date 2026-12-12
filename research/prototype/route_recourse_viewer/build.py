"""Build a single, file-openable HTML screen from the exact archived fixture."""
import hashlib, json, sys
from pathlib import Path

root=Path(__file__).parent
raw=Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest()!='8f2f75b56c0260f1c6595aebb428d07976c80c5474500191aa298cfb2e6d63b8':sys.exit('Pinned parent ledger checksum mismatch')
rows=json.loads(raw)
if len(rows)!=240:sys.exit('Wrong fixture size')
template=(root/'viewer.template.html').read_text(encoding='utf-8')
assert template.count('__PINNED_ROWS__')==template.count('__SOURCE__')==1
data=json.dumps(rows, separators=(',',':')).replace('<',r'\u003c')
s=template.replace('__PINNED_ROWS__',data).replace('__SOURCE__','54abb5d3a8719512cff90ee6303a0a01426ad670')
Path(sys.argv[2]).write_bytes(s.encode('utf-8'))
