"""Check the reconstructed manuscript without importing the patch builder."""
import json
from pathlib import Path
import sys

def walk(o,t):
    if isinstance(o,dict):
        if o.get('t')==t: yield o
        for v in o.values(): yield from walk(v,t)
    elif isinstance(o,list):
        for v in o: yield from walk(v,t)

def words(o):
    return ' '.join(x['c'] for x in walk(o,'Str'))

a,b=[json.loads(Path(x).read_text()) for x in sys.argv[1:]]
old,new=(x['blocks'] for x in (a,b))
assert len(old)==570 and len(new)==582 and old[0]==new[0]
assert words(old[1]).replace('Decision record revision','Joint baseline revision')==words(new[1])
cursor=iter(new[2:])
assert all(any(x==y for x in cursor) for y in old[2:])
assert list(walk(a,'Image'))==list(walk(b,'Image')) and len(list(walk(b,'Image')))==11
head=[words(x) for x in walk(b,'Header')]
assert sum(h.startswith('Chapter ') for h in head)==6
assert sum(h.startswith(('3.25 ','4.25 ','5.18 ')) for h in head)==3
o,n=(list(walk(x,'Table')) for x in (a,b))
add=[q for q in n if q not in o]
assert len(o)==37 and len(n)==38 and len(add)==1 and all(q in n for q in o)
t=add[0]
assert 'T27' in words(t['c'][1])
flat=words(t)
assert all(x in flat for x in ('31 days','72,091','0.93258','8,312.84','44 of 72','21 of 24','304 to 322','+2.28','+15.76'))
links=[x['c'][2][0] for x in walk(t,'Link')]
for token in ('ed925adf75940','d71c51806b5d5','19a72a8e5f2b2','f046611236e87'):
    assert sum(token in u for u in links)==1
assert len(links)==4
assert sum(x['c'][2][0]=='https://doi.org/10.5281/zenodo.23383592' for x in walk(b,'Link'))==1
oldmath,newmath=(list(walk(x,'Math')) for x in (a,b))
assert len(oldmath)==27 and len(newmath)==32
m=[x['c'][1] for x in newmath if x not in oldmath]
assert any(r'\tau_1+\tau_2-\kappa' in s for s in m)
assert '91.01%' in words(b) and '143 reserved FY2025' in words(b)
print('569 inherited blocks exact; 12 added blocks; six chapters, 11 figures, 38 tables, 32 formula nodes; five new exact links')
