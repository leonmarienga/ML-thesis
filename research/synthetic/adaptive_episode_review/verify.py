"""Independent exhaustive scoring of shipped policies; no imports from planner."""
import csv,json
from fractions import Fraction
from itertools import product
from math import lcm,prod

rows=list(csv.DictReader(open("RESULTS.tsv"),delimiter="\t"))
policy=json.load(open("POLICIES.json"))
assert len(rows)==len(policy)==120
marginals=tuple(Fraction(v,100) for v in (75,70,50,20,14,8))

def worlds(sensor,r):
    # Build two discrete laws from independent masks and the ordered Uniform
    # threshold intervals, rather than from a Bernoulli joint-probability table.
    pair_laws=[]
    mix=Fraction(r)
    for p,q in (marginals[0:2],marginals[2:4]):
        stops=sorted({Fraction(0),p,q,Fraction(1)})
        nested={}
        for lo,hi in zip(stops,stops[1:]):
            mid=(lo+hi)/2
            nested[(int(mid<p),int(mid<q))]=hi-lo
        law={}
        for a,b in product((0,1),repeat=2):
            law[a,b]=(1-mix)*(p if a else 1-p)*(q if b else 1-q)+mix*nested.get((a,b),0)
        pair_laws.append(law)
    yf=[]
    for y in product((0,1),repeat=6):
        w=prod(g[k] for g,k in zip(pair_laws,(y[:2],y[2:4])))
        w*=prod(p if v else 1-p for v,p in zip(y[4:],marginals[4:]))
        if sensor=="perfect":
            yf.append((y,y,w))
        else:
            for f in product((0,1),repeat=6):
                correct=sum(a==b for a,b in zip(y,f))
                yf.append((y,f,w*Fraction(4**correct,5**6)))
    den=lcm(*(w.denominator for _,_,w in yf))
    assert sum(w for _,_,w in yf)==1
    assert tuple(sum(w for y,_,w in yf if y[i]) for i in range(6))==marginals
    return [(y,f,int(w*den)) for y,f,w in yf if w],den,len(yf)

groups=(0,0,1,1,2,3)
ranges=0
gainers={}
for sensor,mix in sorted({(row["sensor"],row["mixture"]) for row in rows}):
    events,den,size=worlds(sensor,mix)
    ranges+=size
    for row in (x for x in rows if (x["sensor"],x["mixture"])==(sensor,mix)):
        q=int(row["quota"])
        key="|".join((sensor,mix,row["quota"],row["rule"]))
        decisions=policy[key]
        assert decisions["0,0"]==int(row["first_case_index"])
        h=g=0
        for y,f,w in events:
            m=a=0
            signals=set(); recognized=set()
            for _ in range(q):
                i=decisions[f"{m},{a}"]
                assert isinstance(i,int) and 0<=i<6
                assert not m&(1<<i)
                m+=1<<i
                if f[i]:
                    a+=1<<i
                    signals.add(groups[i])
                    if y[i]: recognized.add(groups[i])
            h+=w*len(recognized)
            g+=w*len(signals-recognized)
        assert Fraction(h,den)==Fraction(row["true_hit_episodes"]),key
        assert Fraction(g,den)==Fraction(row["false_flag_only_episodes"]),key
        gainers[sensor,mix,q,row["rule"]]=Fraction(h,den)
for row in rows:
    s,r,q,k=(row["sensor"],row["mixture"],int(row["quota"]),row["rule"])
    assert gainers[s,r,q,k]-gainers[s,r,q,"fixed-known"]==Fraction(row["gain_vs_fixed_known"])
# Perfect flags give no false flags, and matched models cannot lose to fixed.
assert all(Fraction(x["false_flag_only_episodes"])==0 for x in rows if x["sensor"]=="perfect")
assert all(Fraction(x["gain_vs_fixed_known"])>=0 for x in rows if x["rule"]=="stage-known")
print(f"120 policy rows matched exactly; {ranges} truth/flag atoms across ten laws and sensor settings.")
