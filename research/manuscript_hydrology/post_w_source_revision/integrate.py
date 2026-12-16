import hashlib,json,re,sys
from pathlib import Path
base_path,out=map(Path,sys.argv[1:])
base=base_path.read_bytes()
assert hashlib.sha256(base).hexdigest()=="1514d979ae08a76891ffaa3a3d016247e7b12ab00ea57a3fa0698dcaa5ef1442"
source=base.decode()
sections=json.loads(Path(__file__).with_name('sections.json').read_text())
result=source
for anchor,section in sections.items():
    anchor="\n"+anchor+"\n"
    assert result.count(anchor)==1
    title=section.splitlines()[0]
    assert title not in result
    result=result.replace(anchor,"\n"+section+anchor)
back=result
for section in sections.values():
    back=back.replace(section, "", 1).replace("\n\n\n"+next(k for k,v in sections.items() if v==section),"\n\n"+next(k for k,v in sections.items() if v==section),1)
assert back==source
assert len(re.findall(r'^## Chapter [1-6] ', result, re.M))==6
assert len(re.findall(r'^## Appendix [A-W] ', result, re.M))==23
out.write_bytes(result.encode())
print(hashlib.sha256(result.encode()).hexdigest())
