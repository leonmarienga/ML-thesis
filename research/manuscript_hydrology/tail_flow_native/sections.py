from pathlib import Path
import re,json,sys
out=[]
for group,(file,marker) in enumerate((
("03-methods.md","## Chapter 4 Results"),("04-results.md","## Chapter 5 Discussion and limitations"),("05-discussion.md","## Chapter 6 Conclusion"),("06-conclusion.md","## References")),1):
    for root in map(Path,sys.argv[1:]):
        if (root/file).is_file():
            out.extend((group,marker,s) for s in re.split(r"(?=^### )",(root/file).read_text(),flags=re.M) if s)
assert len(out)==8 and all(s.startswith("### ") for _,_,s in out)
print(json.dumps(out,ensure_ascii=False))
