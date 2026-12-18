from datetime import datetime, timedelta, timezone
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import sys

start = datetime(1992,6,5,tzinfo=timezone.utc)
META = {"07327447": (set(),597167,96556999), "07327550": ({114,115},1534810,254940500)}
raw = Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="e80d648cb3bbc783e40f84776184421fea0ca39519388c46d40f18db11ac79ec"
lines = raw.decode().splitlines()
for station, line in zip(lines[::2],lines[1::2],strict=True):
    miss,total,weighted=META[station]
    vals=[]
    for token in line.split():
        value,_,count=token.partition("*")
        vals += [D(value)]*int(count or 1)
    assert (sum(vals)*10,sum((i+1)*v for i,v in enumerate(vals))*10)==(total,weighted)
    grid = dict(zip((i for i in range(289) if i not in miss),vals,strict=True))
    grid.pop(288)
    complete = [h for h in range(0,288,4) if all(h+j in grid for j in range(4))]
    assert len(complete)==72-len({i//4 for i in miss})
    def at(i):
        return (start+timedelta(minutes=15*i)).strftime("%Y-%m-%d %H:%MZ")
    full_peak=max(grid.values())
    common_peak=max(grid[h+j] for h in complete for j in range(4))
    print(station,"hours",len(complete),"of 72; native peak",full_peak,"common hours",common_peak)
    phase_max=[]
    for j in range(4):
        i=max((h+j for h in complete),key=lambda i:grid[i])
        phase_max.append(grid[i])
        print("point",j*15,grid[i],at(i),"loss",common_peak-grid[i])
    averages={h:sum(grid[h+j] for j in range(4))/4 for h in complete}
    # Independent grouping using UTC datetime keys rather than quarter-hour index.
    groups={}
    for i,x in grid.items():
        k=(start+timedelta(minutes=15*i)).replace(minute=0)
        groups.setdefault(k,[]).append(x)
    independent={k.strftime("%Y-%m-%d %H:%MZ"):sum(v)/len(v) for k,v in groups.items() if len(v)==4}
    assert {at(h):v for h,v in averages.items()}==independent
    assert max(phase_max)==common_peak
    h=max(averages,key=averages.get)
    print("4-point mean",averages[h],at(h),"loss",common_peak-averages[h])
