from fractions import Fraction as F
from itertools import combinations, product
from functools import cache
from pathlib import Path
import csv,json

P = ((F(3,4),F(7,10)),(F(1,2),F(1,5)),(F(7,50),),(F(2,25),))
GROUP = ((0,1),(2,3),(4,),(5,))
SENSORS = {"perfect":(F(1),F(0)), "noisy":(F(4,5),F(1,5))}
LAWS = tuple(F(n,4) for n in range(5))
N=6

def local_tables(g,r,sensor):
    p=P[g]; sensitivity,false_positive=SENSORS[sensor]
    truth=(1-p[0],p[0])
    if len(p)==2:
        both=(1-r)*p[0]*p[1]+r*min(p)
        truth=(1-p[0]-p[1]+both,p[0]-both,p[1]-both,both)
    width=1<<len(p)
    table={}
    def prob(y,f):
        terms=[(sensitivity if y & (1<<j) else false_positive) for j in range(len(p))]
        result=F(1)
        for j,k in enumerate(terms):
            result*=k if f & (1<<j) else (1-k)
        return result
    for m in range(width):
        for a in range(width):
            if a&~m: continue
            mass, hit, false_only = F(0),F(0),F(0)
            for y,f in product(range(width),repeat=2):
                if f&m!=a: continue
                w=truth[y]*prob(y,f)
                mass+=w
                if y&a: hit+=w
                elif a: false_only+=w
            table[m,a]=(mass,hit,false_only)
    return table

def environment(r,sensor):
    tables=[local_tables(g,r,sensor) for g in range(4)]
    @cache
    def joint(m,a):
        chunks=[]
        for i,indices in enumerate(GROUP):
            mask=sum(1<<j for j,k in enumerate(indices) if m&(1<<k))
            flags=sum(1<<j for j,k in enumerate(indices) if a&(1<<k))
            chunks.append(tables[i][mask,flags])
        lower,wrong=F(0),F(0)
        for i,(_,hit,fo) in enumerate(chunks):
            for j,(mass,_,_) in enumerate(chunks):
                if i!=j: hit*=mass;fo*=mass
            lower+=hit;wrong+=fo
        return lower,wrong
    return joint

def adaptive(q,env):
    policy={}
    @cache
    def dp(m,a):
        if m.bit_count()==q: return env(m,a)[0]
        best=None
        for i in range(N):
            b=1<<i
            if m&b: continue
            score=dp(m|b,a)+dp(m|b,a|b)
            if best is None or score>best:
                best=score
                policy[m,a]=i
        return best
    score=dp(0,0)
    # Save only branches reachable through this policy (including zero-probability branches).
    keep={}
    def walk(m,a):
        if m.bit_count()==q: return
        i=keep[m,a]=policy[m,a]
        walk(m|(1<<i),a)
        walk(m|(1<<i),a|(1<<i))
    walk(0,0)
    return keep,score

def use(q,env,policy):
    def loop(m,a):
        if m.bit_count()==q: return env(m,a)
        bit=1<<policy[m,a]
        x,y=loop(m|bit,a),loop(m|bit,a|bit)
        return x[0]+y[0],x[1]+y[1]
    return loop(0,0)

def fixed_policy(ids):
    return {(m,a):i for k,i in enumerate(ids) for m in [sum(1<<s for s in ids[:k])]
            for a in range(1<<N) if not a&~m}

def best_fixed(q,env):
    return max(combinations(range(N),q),key=lambda ids:use(q,env,fixed_policy(ids))[0])

def run():
    rows=[];policies={}
    for sensor,r,q in product(SENSORS,LAWS,(2,3,4)):
        env=environment(r,sensor)
        oracle,opt=adaptive(q,env)
        wrong,_=adaptive(q,environment(F(0),sensor))
        fixed=best_fixed(q,env)
        rank=tuple(sorted(range(N), key=lambda k:-tuple(x for g in P for x in g)[k])[:q])
        ref=use(q,env,fixed_policy(fixed))[0]
        for name,p in (("rank",fixed_policy(rank)),("fixed-known",fixed_policy(fixed)),
                       ("stage-independent",wrong),("stage-known",oracle)):
            x,y=use(q,env,p)
            if name=="stage-known":assert x==opt and x>=ref
            key=f"{sensor}|{r}|{q}|{name}"
            policies[key]={f"{m},{a}":i for (m,a),i in sorted(p.items())}
            rows.append((sensor,str(r),q,name,str(x),str(x-ref),str(y),p[0,0]))
    return rows,policies

if __name__=="__main__":
    rows,policies=run()
    with Path("RESULTS.tsv").open("w",newline="") as f:
        out=csv.writer(f,delimiter="\t",lineterminator="\n")
        out.writerow(("sensor","mixture","quota","rule","true_hit_episodes","gain_vs_fixed_known",
                      "false_flag_only_episodes","first_case_index"))
        out.writerows(rows)
    Path("POLICIES.json").write_text(json.dumps(policies,separators=(",",":"),sort_keys=True)+"\n")
