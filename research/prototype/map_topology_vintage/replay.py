"""Python 3 standard library. Writes a full, deterministically ordered factorial."""
from collections import Counter
from itertools import product
import csv
import heapq
import json
from pathlib import Path

PATH = Path(__file__).resolve().parent
MINUTES = {'P':10, 'Q':6, 'X':4}

def graph(edition):
    # edge = start, end, minutes, stable route key, map way ID
    edges = [('D','Pmid',5,'P','p'), ('Pmid','S',5,'P','p' if edition<90 else 'p2')]
    if edition>=60:
        edges += [('D','Qmid',3,'Q','q'), ('Qmid','S',3,'Q','q')]
    if edition>=90:
        # Xmid shares coordinates with Pmid, deliberately not the same node.
        edges += [('D','Xmid',2,'X','x'), ('Xmid','S',2,'X','x')]
    return edges

def shortest(edges):
    heap=[(0,'D',())]
    seen=set()
    while heap:
        time,node,path=heapq.heappop(heap)
        if node in seen:
            continue
        seen.add(node)
        if node=='S':
            assert len(set(path))==1 and time<=12
            return path[0],time
        for a,b,t,k,_ in edges:
            if a==node:
                heapq.heappush(heap,(time+t,b,path+(k,)))
            elif b==node:
                heapq.heappush(heap,(time+t,a,path+(k,)))
    return '',0

def direct(edition, available):
    return next(((k,MINUTES[k]) for k,e in [('X',90),('Q',60),('P',0)]
                 if edition>=e and k in available), ('',0))

def main():
    early,late=graph(0),graph(90)
    assert len({r[4] for r in early if r[3]=='P'})==1
    assert len({r[4] for r in late if r[3]=='P'})==2
    assert [r[:4] for r in early]==[r[:4] for r in late if r[3]=='P']
    for e in (0,60,90):
        for k in MINUTES:
            edges=[r for r in graph(e) if r[3]==k]
            assert shortest(edges)==direct(e,{k})
    # Endpoint disconnection falsifies a coincident-coordinate pseudo-junction.
    assert shortest([late[0],late[-1]])==('',0)

    rows=[]
    for cutoff,lag,bits in product((0,30,60,90),(0,30),product((0,1),repeat=3)):
        edition=max(e for e in (0,60,90) if e<=max(cutoff-lag,0))
        open_roads={k for k,b in zip(MINUTES,bits) if b}
        cached,tc=shortest(graph(edition))
        future,tf=shortest(late)
        oracle,to=shortest([r for r in late if r[3] in open_roads])
        assert (cached,tc)==direct(edition,MINUTES)
        assert (future,tf)==direct(90,MINUTES)
        assert (oracle,to)==direct(90,open_roads)
        assert {cached} <= {r[3] for r in graph(edition)}
        unavailable=future not in {r[3] for r in graph(edition)}
        assert unavailable==(edition<90)
        rows.append(dict(cutoff=cutoff,lag=lag,edition=edition,mask=''.join(map(str,bits)),
                         cached=cached,future=future,oracle=oracle,cached_min=tc,
                         future_min=tf,oracle_min=to,future_unseen=int(unavailable),
                         cached_arrives=int(cached in open_roads),
                         future_arrives=int(future in open_roads)))
    metrics={}
    for lag in (0,30):
        for label,group in [(str(lag),[r for r in rows if r['lag']==lag])]:
            switches=Counter((r['cached_arrives'],r['future_arrives']) for r in group)
            paired=[r['future_min']-r['cached_min'] for r in group if r['cached_arrives'] and r['future_arrives']]
            metrics[label]=dict(cases=len(group),unseen=sum(r['future_unseen'] for r in group),
              arrivals_cached=sum(r['cached_arrives'] for r in group),
              arrivals_future=sum(r['future_arrives'] for r in group),
              cached_only=switches[1,0],future_only=switches[0,1],
              paired_arrivals=len(paired),paired_time_differences=dict(Counter(sorted(paired))))
    with (PATH/'ledger.csv').open('w',newline='') as file:
        out=csv.DictWriter(file,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    (PATH/'summary.json').write_text(json.dumps(metrics,indent=2)+'\n')
    print(json.dumps(metrics,indent=2))

if __name__=='__main__':
    main()
