"""Independent structure and provenance assertions over Pandoc's parse."""
from collections import Counter
import json
from pathlib import Path
import sys

def walk(obj,kind):
    if isinstance(obj,dict):
        if obj.get('t')==kind:
            yield obj
        for v in obj.values():
            yield from walk(v,kind)
    if isinstance(obj,list):
        for v in obj:
            yield from walk(v,kind)

def words(obj):
    return ' '.join(v['c'] for v in walk(obj,'Str'))

a,b=[json.loads(Path(x).read_text()) for x in sys.argv[1:]]
old,new=a['blocks'],b['blocks']
assert len(old)==582 and len(new)==598 and new[0]==old[0]
assert words(new[1]).replace('Evidence admissibility revision','Joint baseline revision')==words(old[1])
cursor=iter(new[2:])
assert all(any(x==y for x in cursor) for y in old[2:])
assert list(walk(a,'Image'))==list(walk(b,'Image')) and len(list(walk(b,'Image')))==11
head=[words(x) for x in walk(b,'Header')]
assert sum(h.startswith('Chapter ') for h in head)==6
assert all(sum(x.startswith(y) for x in head)==1 for y in ['3.26 ','4.26 ','5.19 '])
ot,nt=[list(walk(x,'Table')) for x in (a,b)]
extra=[t for t in nt if t not in ot]
assert [len(ot),len(nt),len(extra)]==[38,39,1] and all(x in nt for x in ot)
caption=words(extra[0]['c'][1]); assert caption.startswith('T28.')
assert all(x in words(extra[0]) for x in ('1,178.2','1,959.9','3,859.2','71 h 10 min','35.83','63.17','59.11','68.22','63.89','12 days'))
links=[Counter(v['c'][2][0] for v in walk(x,'Link')) for x in (a,b)]
add=links[1]-links[0]
assert len(add)==7 and all(v==1 for v in add.values()) and not links[0]-links[1]
for token in ('46155adcecc6','a6d1f011ece1','bbb9cf0aa422','EMSR605','10.1038/s41597-026-07695-1','1342984','GAO-18-335'):
    assert sum(token in u for u in add)==1
assert [len(list(walk(x,'Math'))) for x in (a,b)]==[32,38]
assert '91.01%' in words(b) and '143 reserved FY2025' in words(b)
print('581 blocks unchanged; 16 added; six chapters; 11 figures; 39 tables; 38 math nodes; seven checked source links')
