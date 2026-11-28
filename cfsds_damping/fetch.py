"""Acquire and verify exact OSF identities from revision 1 (official HTTPS only)."""
import hashlib
import json
import pathlib
import sys
import urllib.request

identities, dest = map(pathlib.Path, sys.argv[1:])
dest.mkdir(exist_ok=True)
def authentic(blob, spec):
    return len(blob) == spec['bytes'] and hashlib.sha256(blob).hexdigest() == spec['sha256']
for year, spec in json.loads(identities.read_text()).items():
    p = dest / spec['name']
    if p.exists() and authentic(p.read_bytes(), spec):
        continue
    with urllib.request.urlopen(spec['url'], timeout=45) as stream:
        blob = stream.read(spec['bytes']+1)
    if not authentic(blob, spec):
        raise ValueError(f'Bad pinned archive for {year}')
    part = p.with_suffix('.part')
    part.write_bytes(blob)
    part.replace(p)
