"""Apply the checkpointed T36 supplement to the exact T35 source."""
import hashlib
import json
from pathlib import Path
import sys

base, target = map(Path,sys.argv[1:])
raw=base.read_bytes()
if hashlib.sha256(raw).hexdigest()!='b5c38e4db0ac07f46ce809f50a0dade7c54b6f4e6612abfb78607dc90f54eab0':
    sys.exit('T35 source digest mismatch')
lines=raw.decode().split('\n')
patch=json.loads(Path(__file__).with_name('PATCH.json').read_text(encoding='utf-8'))
for entry in patch:
    choices=[i for i,s in enumerate(lines) if s.startswith(entry['before'])]
    if len(choices)!=1 or lines[choices[0]-1]!='':
        sys.exit('Anchor mismatch: '+entry['before'])
    i=choices[0]
    lines[i:i]=[s for p in entry['paragraphs'] for s in (p,'')]
target.write_bytes('\n'.join(lines).encode('utf-8'))
