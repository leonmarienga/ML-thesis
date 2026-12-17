from pathlib import Path
import hashlib,sys
p=Path(__file__).resolve().parent
b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=='75164b8ef436e69ce3df294311cdd0d176bbde5376862d6d83ba685cdace307d'
s=b.decode('utf-8')
insertions=[["03-methods.md","## Chapter 4 Results"],["04-results.md","## Chapter 5 Discussion and limitations"],["05-discussion.md","## Chapter 6 Conclusion"],["06-conclusion.md","## References"]]
for f,a in insertions:
 t=(p/f).read_bytes().decode('utf-8')
 assert s.count(a)==1 and t not in s
 s=s.replace(a,t+a)
check=s
for f,_ in insertions:
 check=check.replace((p/f).read_bytes().decode('utf-8'),'')
assert check.encode()==b
Path(sys.argv[2]).write_bytes(s.encode('utf-8'))
