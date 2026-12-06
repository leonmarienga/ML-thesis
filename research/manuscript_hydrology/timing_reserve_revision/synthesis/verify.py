"""Independently check the scoped rewrite and evidence anchors."""
import csv,hashlib,json,re,subprocess,sys
from pathlib import Path

p,q=map(Path,sys.argv[1:3])
def split(s):
    return re.fullmatch(r"(.*?)(## Chapter 6 Conclusion\n.*?)(## References\n.*)",s,flags=re.S).groups()
a=split(p.read_text())
b=split(q.read_text())
assert a[0]==b[0] and a[2]==b[2]
before=[x.strip() for x in a[1].split("\n\n")[1:] if x.strip()]
assert len(before)==18
with Path(__file__).with_name("TRACE.tsv").open() as f:
    assert [int(x["prior_paragraph"]) for x in csv.DictReader(f,delimiter="\t")]==list(range(1,19))
def ast(p):
    return json.loads(subprocess.check_output(["pandoc","-f","markdown","-t","json",str(p)]))["blocks"]
def counts(blocks):
    return {t:sum(x["t"]==t for x in blocks) for t in ("Table","Header","Para")}
aa,bb=map(ast,(p,q))
aa,bb=map(counts,(aa,bb))
assert aa["Table"]==bb["Table"]==33
assert bb["Header"]==aa["Header"]+2
assert sum(s.startswith("## Chapter ") for s in q.read_text().splitlines())==6
assert all(b[1].count(f"**RQ{i}:")==1 for i in range(1,6))
for term in ("830 of 912","91.01%","$5.015 million","Four routing rules","143 reserved FY2025","no sampled crossings","quarantined","immediate-action baseline","No human-only"):
    assert term in b[1],term
assert "830/912" in a[0] and "91.01%" in a[0] and "$5.015 million" in a[0]
ow,nw=[len(x[1].split()) for x in (a,b)]
assert nw<ow
print(json.dumps(dict(outside_conclusion="exact",old_words=ow,new_words=nw,prior_paragraph_mapping=len(before),
    questions=5,tables=33,source_sha256=hashlib.sha256(q.read_bytes()).hexdigest()),sort_keys=True))
