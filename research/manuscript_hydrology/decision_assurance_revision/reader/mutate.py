"""Prove that identified bad inputs fail the reader gates."""
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import subprocess
import sys

base,new,receipts,source,resources = map(Path,sys.argv[1:])
raw=new.read_bytes()
assert raw.count(b'15.340')==1
tests={
 'altered_new_cell':raw.replace(b'15.340',b'15.341',1),
 'automatic_dependency':raw.replace(b'</body>',b'<img src="https://example.invalid/automatic"></body>',1),
 'broken_chapter_anchor':raw.replace(b'href="#chapter-6-conclusion"',b'href="#absent-chapter-6"',1),
}
runs={}
with TemporaryDirectory() as d:
    root=Path(d)
    for name,mutant in tests.items():
        f=root/name
        f.write_bytes(mutant)
        assert raw!=mutant
        r=subprocess.run([sys.executable,'-B','verify.py',base,f,receipts],capture_output=True)
        assert r.returncode != 0 and b'AssertionError' in r.stderr, name
        runs[name]='refused'
    f=root/'changed.md'
    f.write_bytes(source.read_bytes()+b'\n')
    r=subprocess.run([sys.executable,'-B','-I','-S','new_builder.py',f,'.',resources,root/'refused.html'],capture_output=True)
    assert r.returncode and b'Manuscript SHA-256 mismatch' in r.stderr
    runs['wrong_source']='refused'
    f=root/'wrong_builder.py'
    f.write_bytes(Path('parent_builder.py').read_bytes()+b'\n')
    r=subprocess.run([sys.executable,'-B','-I','-S','adapt.py',f,root/'wrong.py'],capture_output=True)
    assert r.returncode and b'incorrect parent reader builder' in r.stderr
    runs['wrong_parent_builder']='refused'
print(json.dumps(runs,indent=2,sort_keys=True))
