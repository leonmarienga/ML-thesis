"""Apply the checkpointed T35 supplement to the exact T34 source."""
import hashlib
import json
from pathlib import Path
import sys

base, target = map(Path,sys.argv[1:])
raw=base.read_bytes()
if hashlib.sha256(raw).hexdigest()!='d689325c3a8c0c94cea292f7cd605f31723e13e42653cbaa436d2214545e15df':
    sys.exit('T34 source digest mismatch')
lines=raw.decode().split('\n')
patch=json.loads(Path(__file__).with_name('PATCH.json').read_text(encoding='utf-8'))
for entry in patch:
    choices=[i for i,s in enumerate(lines) if s.startswith(entry['before'])]
    if len(choices)!=1 or lines[choices[0]-1]!='':
        sys.exit('Anchor mismatch: '+entry['before'])
    i=choices[0]
    lines[i:i]=[s for p in entry['paragraphs'] for s in (p,'')]
target.write_bytes('\n'.join(lines).encode('utf-8'))
