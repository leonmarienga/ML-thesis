import hashlib,json,sys
from pathlib import Path
src, ops, dst = map(Path, sys.argv[1:])
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="fe152f8b29847ade55d1f1e6bbb3a4f9f9976ad1931c91e589747a97105ee9e4"
updated=raw.decode()
edits=json.loads(ops.read_text())
for anchor,block in edits.items():
    key="\n"+anchor+"\n"
    assert updated.count(key)==1 and block not in updated
    updated=updated.replace(key,"\n"+block+anchor+"\n",1)
restored=updated
for block in edits.values():
    assert restored.count(block)==1
    restored=restored.replace(block,"",1)
assert restored.encode()==raw and updated.count("\n## Chapter ")==6
dst.write_text(updated)
