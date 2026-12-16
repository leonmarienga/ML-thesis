from hashlib import sha256
from heapq import heapify, heappop, heappush
from json import dumps

arrivals = [0]*300 + [60]*299 + [1440]
rows = []
for bays, service in [(5,5),(1,5),(5,20)]:
    free=[0]*bays
    heapify(free)
    ledger=[]
    for r in arrivals:
        start=max(r,heappop(free))
        ledger.append([r,start,start+service])
        heappush(free,start+service)
    w=sorted(start-r for r,start,end in ledger)
    rows.append(dict(bays=bays,service=service,staff=5,arrivals=len(ledger),
        first_end=min(i[2] for i in ledger),last_end=max(i[2] for i in ledger),
        median=w[299],p95=w[569],over120=sum(s>120 for s in w),
        over360=sum(s>360 for s in w),sha256=sha256(dumps(ledger,separators=(',',':')).encode()).hexdigest()))
print(dumps(rows,indent=2))
