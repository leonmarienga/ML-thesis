"""Insert the T41 supplement only into the exact pinned T40 source."""
import hashlib
import json
from pathlib import Path
import sys

base,target=map(Path,sys.argv[1:])
data=base.read_bytes()
if hashlib.sha256(data).hexdigest()!='575a02b9ca768372cdc013d157c04cd8283298dca75dc39773c996c61aa31e30':
    sys.exit('T40 source digest mismatch')
lines=data.decode().split('\n')
for item in json.loads(Path(__file__).with_name('PATCH.json').read_text()):
    points=[i for i,line in enumerate(lines) if line.startswith(item['before'])]
    if len(points)!=1 or points[0]==0 or lines[points[0]-1]!='':
        sys.exit('Missing or ambiguous anchor: '+item['before'])
    i=points[0]
    lines[i:i]=[v for p in item['blocks'] for v in (p,'')]
target.write_bytes('\n'.join(lines).encode())
