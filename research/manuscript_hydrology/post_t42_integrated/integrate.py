"""Construct the next editable Markdown source using two exact pinned inputs."""
from pathlib import Path
from hashlib import sha256
import re
import sys

def read(p,expected):
    raw=p.read_bytes()
    if sha256(raw).hexdigest()!=expected:
        raise SystemExit(f'Digest mismatch: {p.name}')
    return raw.decode('utf-8')

base,insert,out=map(Path,sys.argv[1:])
text=read(base,'70a60e7231c897ef5e6d19070128bdd92d1b6158e1634a9235c82591c3e39c38')
source=read(insert,'6eb0b441877cf6c870773150ff2538b9529aba80f11c4e08f8a11bd910debb31')
refs=dict(re.findall(r'^([1-4])\. (\[[^\n]+\]\(https://[^)]+\))\.$',source,re.M))
assert len(refs)==4
heads={
 '3':('3.35 Align the evidence with the intended decision','## Chapter 4 Results'),
 '4':('4.36 New evidence boundaries and structural sensitivity','## Chapter 5 Discussion and limitations'),
 '5':('5.26 What the additional evidence justifies','## Chapter 6 Conclusion'),
 '6':('6.6 Scope after the additional source and prototype checks','## References')
}
assert '**Table T43.**' not in text
for chapter,(title,anchor) in heads.items():
    body=re.search(rf'^## Chapter {chapter}[^\n]+\n\n(.*?)(?=^## )',source,re.M|re.S).group(1).strip()
    body=re.sub(r'\[([1-4])\]',lambda m:refs[m[1]],body)
    if chapter=='3':
        body=body.replace('q(t) = a(1−a)^t x + d(1−d)^t y',r'$q(t)=a(1-a)^t x+d(1-d)^t y$')
        body=body.replace('interval on x+y','interval on $x+y$')
    if chapter=='4':
        body=body.replace('| Evidence unit','**Table T43.** Selected source-admission and model stress-test results.\n\n| Evidence unit',1)
        body += '''

The [Walnut Gulch audit](https://github.com/leonmarienga/ML-thesis/blob/acb75e1bf10087dc775a52ab2cbc4e103c656ec1/research/physical/walnut_gulch_pairing_gate/REPORT.md) matched Flume 6 to its catchment and located a July 2022 development hydrograph. Gauge operations, paired rainfall clocks and breakpoint-specific quality codes are still unresolved. A summary approval flag cannot be used to certify the sampled peak. No held-out physical result was calculated.

The [separate offline route evidence panel](https://github.com/leonmarienga/ML-thesis/blob/e3208cf87858aaf4dc6e7f52e557a413ff830bca/research/prototype/migori_evidence_panel/REPORT.md) keeps historical documents and a fictional timing exercise in distinct modes. In the fictional exercise, the reopening instruction is unavailable until receipt even when its effective time has passed. Three viewport sizes passed the offline checks. This tests the display of notices, not field logistics or user performance.'''
    needle='\n'+anchor+'\n'
    assert text.count(needle)==1
    text=text.replace(needle,'\n### '+title+'\n\n'+body+'\n\n'+anchor+'\n',1)
out.write_bytes(text.encode('utf-8'))
