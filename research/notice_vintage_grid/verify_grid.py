"""Independently reconstruct notice queues, decisions and aggregate counts."""
from collections import defaultdict
import csv
from pathlib import Path
import sys
import json

rules=("oracle","plan_binary","plan_class","report_class","fresh_report_class")

def verify(path):
    rows=list(csv.DictReader(path.open(newline="")))
    seen={}
    grid=defaultdict(set)
    totals=defaultdict(lambda:[0,0,0,0,0,0])
    assert len(rows)==576
    for row in rows:
        world,start,reclose,delay,offset,d=(int(row[k]) for k in ("world","open_day","reclosing","delay","plan_offset","day"))
        vehicle=row["vehicle"]; assert vehicle in {"standard","wide"}
        assert start in {1,3,5} and reclose in {0,1} and delay in {0,2} and offset in {-2,0,2} and 1<=d<=8
        grid[world].add((start,reclose,delay,offset,vehicle))
        assert (world,d) not in seen
        seen[world,d]=True
        state={i:(i>=start and not(reclose and i>=start+2)) for i in range(-2,9)}
        notice=[(0,"closed"),(start+delay,"restricted")]
        if reclose:notice.append((start+2+delay,"reclosed"))
        received=[(t,value) for t,value in notice if t<=d]
        last_t,last=received[-1]
        classok=vehicle=="standard"
        plan=last!="reclosed" and (last=="restricted" or d>=start+offset)
        oracle=state[d] and classok
        expected=(oracle,plan,plan and classok,last=="restricted" and classok,last=="restricted" and classok and d-last_t<=1)
        ids=("all",vehicle,f"delay_{delay}")
        for rule,exp in zip(rules,expected):
            dispatch=int(row[rule])
            assert dispatch==int(exp),(world,d,rule)
            if rule!="plan_binary" and not classok:assert dispatch==0
            if delay==0 and rule=="report_class":assert dispatch==int(oracle)
            for key in ids:
                v=totals[key,rule]
                for j,k in enumerate((1,oracle,dispatch,dispatch and oracle,dispatch and not oracle,not dispatch and oracle)):v[j]+=int(k)
    assert len(grid)==72 and all(len(s)==1 for s in grid.values()) and len(set(map(tuple,grid.values())))==72
    out={}
    for (key,rule),(n,e,d,s,f,m) in sorted(totals.items()):
        assert d==s+f and e==s+m
        out.setdefault(key,{})[rule]={"slots":n,"eligible":e,"dispatch":d,"true_eligible_dispatch":s,
            "false_dispatch":f,"missed_eligible":m,"dispatch_rate":round(d/n,6),"false_dispatch_rate":round(f/(n-e),6) if n>e else None,"missed_eligible_rate":round(m/e,6) if e else None}
    return out

if __name__=="__main__":
    print(json.dumps(verify(Path(sys.argv[1])),indent=2,sort_keys=True))
