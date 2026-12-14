"""Insert the T42 supplement only into the exact pinned T41 source."""
import hashlib
import json
from pathlib import Path
import sys

base,target=map(Path,sys.argv[1:])
data=base.read_bytes()
if hashlib.sha256(data).hexdigest()!='d7be001701e499544c772848f3c60d459473ef42aa0f04f560033648df1ece0a':
    sys.exit('T41 source digest mismatch')
lines=data.decode().split('\n')
for item in json.loads(Path(__file__).with_name('PATCH.json').read_text()):
    points=[i for i,line in enumerate(lines) if line.startswith(item['before'])]
    if len(points)!=1 or points[0]==0 or lines[points[0]-1]!='':
        sys.exit('Missing or ambiguous anchor: '+item['before'])
    i=points[0]
    lines[i:i]=[v for p in item['blocks'] for v in (p,'')]
target.write_bytes('\n'.join(lines).encode())
