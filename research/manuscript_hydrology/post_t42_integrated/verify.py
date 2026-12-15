from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path

here=Path.cwd()
base=json.loads((here/'base.json').read_text())['blocks']
rev=json.loads((here/'updated.json').read_text())['blocks']
position=0
for block in rev:
    if position<len(base) and block==base[position]:
        position+=1
assert position==len(base), f'{position} of {len(base)} original blocks preserved'
flatten=lambda b:' '.join(n["c"] for n in b["c"][2] if n["t"]=="Str")
heads=[flatten(b) for b in rev if b['t']=='Header']
assert len([h for h in heads if h.startswith('Chapter ')])==6
assert all(sum(h.startswith(p+' ') for h in heads)==1 for p in ('3.35','4.36','5.26','6.6'))

class Proof(HTMLParser):
    def __init__(self):
        super().__init__(); self.figures=0; self.math=0
    def handle_starttag(self, tag, attrs):
        if tag=='img':
            self.figures+=1
            assert dict(attrs)['src'].startswith('data:')
        if tag=="svg": self.figures+=1
        if tag=='math': self.math+=1
data=(here/'proof.html').read_bytes()
html=data.decode()
tree=Proof()
tree.feed(html)
assert tree.figures==11 and tree.math>=2
assert html.count('Table T43.')==1
for sha in ['7fad335bbbb73ba68a83d5c35aa6d15bcfb683b8','710bb90037d5822d59dfc9570cef379ddbcf8c0c',
            'd636f1815ecc0ec34a69f16ffc84ed93d992a255','f31d3d038564dec482ed37014c86db3c74c98c20',
            'acb75e1bf10087dc775a52ab2cbc4e103c656ec1','e3208cf87858aaf4dc6e7f52e557a413ff830bca']:
    assert sha in html
print(json.dumps({'old_blocks_retained':position,'new_blocks':len(rev)-len(base),'figures_embedded':tree.figures,
    'mathml_elements':tree.math,'source_sha256':sha256((here/'Manuscript_Source.md').read_bytes()).hexdigest(),
    'proof_sha256':sha256(data).hexdigest()},sort_keys=True,indent=2))
