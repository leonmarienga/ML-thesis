"""No observed data. One-sided nonrandomized matched detection design."""
import csv
from math import fsum
import sys

LIMIT=2500
D=(.10,.25,.50)
W=(.60,.70,.80)
T=(.80,.90)

def boundary(n):
    """Smallest winning count whose exact null tail is at most 1/20."""
    cap=1<<n
    tail=0
    k=n
    top=1
    while 20*(tail+top)<=cap:
        tail+=top
        top=top*k//(n-k+1)
        k-=1
    return k+1

def binom_step(weights,p):
    q=1-p
    return [q*weights[0]]+[p*a+q*b for a,b in zip(weights,weights[1:])]+[p*weights[-1]]

def main():
    out=csv.writer(sys.stdout,lineterminator=chr(10))
    out.writerow(("discordance_probability","conditional_win_probability","power_target","min_discordant_pairs",
                  "min_independent_positive_episodes","previous_power","power","null_size"))
    condition={p:[0.] for p in (.5,*W)}
    current={p:[1.] for p in condition}
    at={p:{} for p in W}
    cross={(d,w,t):None for d in D for w in W for t in T}
    mix={d:[1.] for d in D}
    before={(d,w):0. for d in D for w in W}
    for n in range(1,LIMIT+1):
        k=boundary(n)
        for p in current:
            current[p]=binom_step(current[p],p)
            c=fsum(current[p][k:])
            condition[p].append(c)
            if p in W:
                for t in T:
                    if t not in at[p] and c>=t:at[p][t]=n
        for d in D:
            mix[d]=binom_step(mix[d],d)
            for w in W:
                pow_=fsum(a*b for a,b in zip(mix[d],condition[w]))
                for t in T:
                    key=(d,w,t)
                    if cross[key] is None and pow_>=t:
                        null=fsum(a*b for a,b in zip(mix[d],condition[.5]))
                        cross[key]=(n,before[d,w],pow_,null)
                before[d,w]=pow_
        if all(cross.values()):break
    if not all(cross.values()):raise ValueError("Search limit missing a target")
    for (d,w,t),(n,b,p,a) in cross.items():
        out.writerow((f"{d:.2f}",f"{w:.2f}",f"{t:.2f}",at[w][t],n,f"{b:.12f}",f"{p:.12f}",f"{a:.12f}"))

if __name__=="__main__":
    main()
