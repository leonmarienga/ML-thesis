import hashlib, json, sys
from pathlib import Path
src, edits, output = map(Path,sys.argv[1:])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="d6fa5e7fd3cd231455efdd0ae1fa3d3ef1c5843b20995bdb2d759237449b057d"
old=raw.decode()
blocks=json.loads(edits.read_text())
new=old
for anchor, insert in blocks.items():
    assert new.count("\n"+anchor+"\n")==1
    assert insert not in new
    new=new.replace("\n"+anchor+"\n","\n"+insert+anchor+"\n",1)
    assert new.count(insert)==1
restored=new
for insert in blocks.values():
    restored=restored.replace(insert,"",1)
assert restored.encode()==raw
assert new.count("\n## Chapter ")==6
output.write_bytes(new.encode())
