"""Compare numeric anchors in Table S1 with the final replay cell."""
from hashlib import sha256
import json,sys
from pathlib import Path

b=Path(sys.argv[1]).read_bytes()
assert sha256(b).hexdigest()=='c980d46ca3914fd477471716e82f9164718b97a3b6d6a6b8c8d0e32d379323a0'
app=b.decode().split('## Appendix S Evidence when verification is incomplete\n',1)[1]
rows=[s.split('|')[2].strip() for s in app.splitlines() if s.startswith('| RQ')]
doc=json.loads(Path('Appendix_S.executed.ipynb').read_text())
stream=''.join(doc['cells'][-1]['outputs'][0]['text'])
res=[line.split(' | ')[1] for line in stream.splitlines() if ' | ' in line]
tests=[
    ('−5.00','[−17.50, 10.83]','[6.00, 10.83]','9.67'),
    ('16:44 UTC','4.57 km'),
    ('180/180','35','145/180'),
    ('7/4','2','189'),
    ('1/64','1/8'),
]
assert len(rows)==len(res)==len(tests)
for a,b,g in zip(rows,res,tests):
    for t in g:
        assert t in a and t in b,(t,a,b)
print(f'PASS: {sum(map(len,tests))} preserved numeric anchors across all {len(rows)} manuscript rows.')
