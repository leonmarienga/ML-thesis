import itertools
import json
from fractions import Fraction

POLICIES = ("fcfs", "shortest", "edf", "hold1", "hold2", "hold3", "hold4", "oracle")

def metrics(jobs, starts):
    served = set(starts)
    idle = sum(
        not any(s <= t < s + jobs[k][1] for k, s in starts.items())
        and ("A" not in served or t < starts["A"]) and t + 3 <= 8
        for t in range(8)
    )
    return {"v": int("V" in served), "units": sum(jobs[k][3] for k in served),
            "all": int(len(served) == 3), "a": int("A" in served), "b": int("B" in served),
            "dock_idle_a_waiting": idle, "starts": starts}

def online(jobs, rule):
    t = 0
    starts = {}
    while t < 8:
        ready = [k for k, (r,p,d,u) in jobs.items() if r <= t and t + p <= d and k not in starts]
        if rule.startswith("hold") and 0 < t < int(rule[-1]) and ("V" not in jobs or jobs["V"][0] > t):
            t += 1
            continue
        if not ready:
            t += 1
            continue
        if rule == "fcfs":
            key = lambda k: (jobs[k][0], k)
        elif rule == "shortest":
            key = lambda k: (jobs[k][1], jobs[k][2], k)
        else:
            key = lambda k: (jobs[k][2], k)
        k = "V" if rule.startswith("hold") and "V" in ready else min(ready, key=key)
        starts[k] = t
        t += jobs[k][1]
    return starts

def oracle(jobs):
    best = None
    for n in range(len(jobs)+1):
        for seq in itertools.permutations(jobs, n):
            t = 0
            starts = {}
            for k in seq:
                r,p,d,u = jobs[k]
                t = max(t,r)
                if t+p > d:
                    break
                starts[k] = t
                t += p
            else:
                rank = (-int("V" in starts), -sum(jobs[k][3] for k in starts), tuple(sorted(starts.items())))
                if best is None or rank < best[0]:
                    best = rank, starts
    return best[1]

def main():
    worlds=[]
    for d in (4,5,6):
        for r,p in [*itertools.product(range(1,6), range(1,4)), (None,None)]:
            jobs={"A":(0,3,8,3), "B":(0,1,3,2)}
            if r is not None:
                jobs["V"]=(r,p,d,2)
            worlds.append({"deadline":d,"arrival":r,"duration":p,"scores":{
                k: metrics(jobs, oracle(jobs) if k=="oracle" else online(jobs,k)) for k in POLICIES}})
    metrics_keys=list(worlds[0]["scores"]["fcfs"])[:-1]
    group=lambda vals,k,m: sum(el["scores"][k][m] for el in vals)
    arrivals=[x for x in worlds if x["arrival"] is not None]
    absent=[x for x in worlds if x["arrival"] is None]
    summary={k:{m:group(worlds,k,m) for m in metrics_keys} for k in POLICIES}
    def expected(k,m,q):
        return ((1-q)*Fraction(group(arrivals,k,m),len(arrivals))+
                q*Fraction(group(absent,k,m),len(absent)))
    contrasts = {str(q):{k:{m:str(expected(k,m,q)-expected("edf",m,q))
        for m in ("v","units","all")} for k in POLICIES if k!="oracle"}
        for q in (Fraction(i,4) for i in range(5))}
    pairs={k:{"v_gains":sum(x["scores"][k]["v"]>x["scores"]["edf"]["v"] for x in worlds),
              "v_losses":sum(x["scores"][k]["v"]<x["scores"]["edf"]["v"] for x in worlds),
              "unit_gains":sum(x["scores"][k]["units"]>x["scores"]["edf"]["units"] for x in worlds),
              "unit_losses":sum(x["scores"][k]["units"]<x["scores"]["edf"]["units"] for x in worlds)}
           for k in POLICIES}
    print(json.dumps(dict(summary=summary, contrasts=contrasts, pairs=pairs, worlds=worlds),sort_keys=True,separators=(",",":")))

if __name__ == "__main__":
    main()
