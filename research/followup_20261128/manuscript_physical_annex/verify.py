"""Editorial integrity probes: no mutation of base and fail on source drift."""
from pathlib import Path
import sys,tempfile
import build
folder,edition=map(Path,sys.argv[1:])
a=build.read_all(folder)
m,annex,n=build.integrate(a)
assert n==5
assert m.count('## Chapter ')==6
assert m.endswith(annex)
assert m.count('**Table T13.**')==m.count('**Table T14.**')==1
assert edition.joinpath('APPENDIX_E.md').read_bytes()==annex.encode()
assert edition.joinpath('THESIS_PHYSICAL_FOLLOWUP.md').read_bytes()==m.encode()
with tempfile.TemporaryDirectory() as t:
    p=Path(t)
    for k in a:(p/k).write_bytes(a[k].encode())
    assert build.read_all(p)==a
    (p/'nhc').write_bytes((p/'nhc').read_bytes()+b'\n')
    try:build.read_all(p)
    except ValueError as e:assert str(e)=='input hash mismatch: nhc'
    else:raise AssertionError('hash mutation accepted')
a['base']+='## Chapter 6 Conclusion\n'
try:build.integrate(a)
except ValueError as e:assert str(e).startswith('ambiguous editorial anchor')
else:raise AssertionError('duplicate marker accepted')
print('Six chapters, unique table labels, standalone annex, exact build and both negative controls passed.')
