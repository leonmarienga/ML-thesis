from collections import defaultdict
from itertools import groupby
import csv
from pathlib import Path

p=Path(__file__).parent/'out'
groups=defaultdict(list)
for line in csv.DictReader((p/'SCORES.csv').open()):
    groups[line['arm']].append(line)
assert len(groups)==3 and all(len(x)==376 for x in groups.values())
keys=lambda x: {(i['case'],i['year'],i['band0']) for i in x}
assert len({frozenset(keys(x)) for x in groups.values()})==1
checks=0
for exp in csv.DictReader((p/'RESULTS.csv').open()):
    rows=groups[exp['arm']]
    for target in (4,5):
        y=lambda r:int(r['band0'])>=target
        pr=lambda r:int(r['pred0'])==target
        col='p200' if target==4 else 'p500'
        for key,value in [('actual',sum(int(r['band0'])==target for r in rows)),('predicted',sum(map(pr,rows))),('tp',sum(pr(r) and int(r['band0'])==target for r in rows))]:
            assert value==int(exp[f'band{target+1}_{key}'])
        sort=sorted(rows,key=lambda x:-float(x[col]))
        seen=tp=0; ap=0
        for _,group in groupby(sort,key=lambda x:float(x[col])):
            g=list(group); inc=sum(map(y,g)); seen+=len(g);tp+=inc
            ap+=inc*tp/seen
        assert abs(ap/tp-float(exp[col+'_AP']))<5.1e-11
        chosen=[]
        for year in {r['year'] for r in rows}:
            f=[r for r in rows if r['year']==year]
            chosen.extend(sorted(f,key=lambda x:(-float(x[col]),int(x['case'])))[:(len(f)+9)//10])
        assert (len(chosen),sum(map(y,chosen)))==(int(exp[col+'_review_n']),int(exp[col+'_review_hits']))
        checks+=6
print(f'{checks} independent summary checks across 1,128 prediction rows.')
