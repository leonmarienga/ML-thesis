"""Insert the T38 supplement only into the exact pinned T37 source."""
import hashlib
import json
from pathlib import Path
import sys

base,target=map(Path,sys.argv[1:])
data=base.read_bytes()
if hashlib.sha256(data).hexdigest()!='aae6d5acc93b4f07ba1df2391d8e122b1840ab9fa00ad08fce40b1f7a65b53f0':
    sys.exit('T37 source digest mismatch')
lines=data.decode().split('\n')
for item in json.loads(Path(__file__).with_name('PATCH.json').read_text()):
    points=[i for i,line in enumerate(lines) if line.startswith(item['before'])]
    if len(points)!=1 or points[0]==0 or lines[points[0]-1]!='':
        sys.exit('Missing or ambiguous anchor: '+item['before'])
    i=points[0]
    lines[i:i]=[v for p in item['blocks'] for v in (p,'')]
target.write_bytes('\n'.join(lines).encode())
