"""Apply the checkpointed T37 supplement to the exact T36 source."""
import hashlib
import json
from pathlib import Path
import sys

base, target = map(Path,sys.argv[1:])
raw=base.read_bytes()
if hashlib.sha256(raw).hexdigest()!='f59fc775c3578e9d65d552d0a279c1e638d99379010cc2bfbde3610a8e957cff':
    sys.exit('T36 source digest mismatch')
lines=raw.decode().split('\n')
patch=json.loads(Path(__file__).with_name('PATCH.json').read_text(encoding='utf-8'))
for entry in patch:
    choices=[i for i,s in enumerate(lines) if s.startswith(entry['before'])]
    if len(choices)!=1 or lines[choices[0]-1]!='':
        sys.exit('Anchor mismatch: '+entry['before'])
    i=choices[0]
    lines[i:i]=[s for p in entry['blocks'] for s in (p,'')]
target.write_bytes('\n'.join(lines).encode('utf-8'))
