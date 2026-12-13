"""Insert the T40 supplement only into the exact pinned T39 source."""
import hashlib
import json
from pathlib import Path
import sys

base,target=map(Path,sys.argv[1:])
data=base.read_bytes()
if hashlib.sha256(data).hexdigest()!='8b858b50e1852ebe3c147164ad934d4a9cb0d83ac860f9be7fb80d1c0280baa2':
    sys.exit('T39 source digest mismatch')
lines=data.decode().split('\n')
for item in json.loads(Path(__file__).with_name('PATCH.json').read_text()):
    points=[i for i,line in enumerate(lines) if line.startswith(item['before'])]
    if len(points)!=1 or points[0]==0 or lines[points[0]-1]!='':
        sys.exit('Missing or ambiguous anchor: '+item['before'])
    i=points[0]
    lines[i:i]=[v for p in item['blocks'] for v in (p,'')]
target.write_bytes('\n'.join(lines).encode())
