"""Verify a minimal next-edition evidence directory; no network or training."""
from hashlib import sha1,sha256
import gzip
from pathlib import Path
import json
import os
import subprocess
import sys

here=Path(__file__).resolve().parent
stage=Path(sys.argv[1]).resolve()
pin=json.loads((here/'manifest.json').read_text())
seen=set()
for row in pin['files']:
    path=Path(row['path'])
    assert not path.is_absolute() and '..' not in path.parts and path not in seen
    seen.add(path)
    f=(stage/path).resolve()
    assert f.is_relative_to(stage)
    raw=f.read_bytes()
    assert sha256(raw).hexdigest()==row['sha256'], path
    assert sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==row['blob'], path

def run(d,src):
    return subprocess.check_output([sys.executable,'-BI',src],cwd=stage/d,
      env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})

root=Path('research')
syn=root/'synthetic/runoff_profiled_bounds'
with gzip.open(stage/syn/'results.json.gz','rb') as f:
    assert run(syn,'study.py')==f.read()
wal=root/'physical/walnut_gulch_pairing_gate'
assert run(wal,'area_check.py')==(stage/wal/'arithmetic.json').read_bytes()
proto=root/'prototype/migori_evidence_panel'
receipt=json.loads(run(proto,'test.py'))
expected=json.loads((stage/proto/'result.json').read_bytes())
assert receipt==expected, (receipt,expected)
print(json.dumps({'source_commit':pin['source_commit'],'pinned_files':len(seen),
                  'runoff_complete_ledger':'matched','walnut_unit_arithmetic':'matched',
                  'offline_route_browser':receipt,'scope':'next-edition supplement only'},indent=2,sort_keys=True))
