"""Check all emitted metrics via direct augmented least squares and independent routing arithmetic."""
from collections import defaultdict
import csv
import experiment as e
import math
import numpy as np

def oracle(seed, rg, noise):
    z=np.random.default_rng(seed)
    loc=int(z.integers(0,9))
    b=z.uniform(0,.24,12)
    height=z.uniform(.3,2.2)
    width=z.uniform(.6,2.7)
    rain=[float(base)+height*math.exp(-((t-loc)/width)**2/2)
          for t,base in enumerate(b)]
    initial=float(z.uniform(0,2))
    used=0.
    truth=[]
    matrix=[]
    budgets=[]
    for t,inflow in enumerate(rain):
        budget=initial+sum(rain[:t+1])
        available=budget-used
        fraction=(.35 if rg==0 else .13 if rg==1 else
                  sorted((.08,.07+.14*available,.78))[1])
        outflow=available*fraction
        used+=outflow
        truth.append(outflow)
        matrix.append(list(reversed(rain[:t+1]))+[0.]*(11-t)+
                      [initial if t==j else 0. for j in range(12)])
        budgets.append(budget)
    if noise:
        truth=np.array(truth)+z.normal(0,noise,12)
    return np.asarray(matrix),np.asarray(truth),np.asarray(budgets)

def regress(rows, prior=None):
    x=np.concatenate([r[0] for r in rows])
    y=np.concatenate([r[1] for r in rows])
    eye=np.eye(24)
    blocks=[x,eye]
    targets=[y,np.zeros(24)]
    if prior is not None:
        blocks.append(8*eye)
        targets.append(8*prior)
    return np.linalg.lstsq(np.vstack(blocks),np.concatenate(targets),rcond=None)[0]

def evaluate(p,y,b):
    used=0.
    excess=0.
    for amount,budget in zip(p,b):
        used+=amount
        excess=max(excess,used-budget)
    pk=lambda ratings:max(range(12),key=lambda i:ratings[i])
    return (sum(abs(p[i]-y[i]) for i in range(12))/12,abs(max(p)-max(y)),
            abs(pk(p)-pk(y)),float(excess),sum(q<0 for q in p)/12)

def verify():
    with open("ledger.csv") as f:
        rows=iter(csv.DictReader(f))
        max_error=0.
        count=0
        for seed in range(8):
            prior=regress([oracle([20261201,seed,0,i],0,0) for i in range(512)])
            for rg,regime in enumerate(e.REGIMES):
                local=[oracle([20261201,seed,1,rg,i],rg,.10) for i in range(16)]
                targets=[oracle([20261201,seed,2,rg,i],rg,0) for i in range(64)]
                for n in (4,16):
                    sample=local[:n]
                    metric=[0.,0.]
                    for i,(x,y,b) in enumerate(sample):
                        for j,center in enumerate((None,prior)):
                            coef=regress(sample[:i]+sample[i+1:],center)
                            metric[j]+=sum(abs(x@coef-y))/12
                    select=metric[1]<metric[0]
                    a,b=regress(sample),regress(sample,prior)
                    for label,co in zip(e.MODELS,(a,prior,b,b if select else a)):
                        for idx,(x,y,budget) in enumerate(targets):
                            row=next(rows)
                            assert tuple(row[k] for k in e.FIELDS[:5]) == (str(seed),regime,str(n),label,str(idx))
                            expected=evaluate(x@co,y,budget)
                            assert row["adaptive_transfer"]==(str(int(select)) if label=="adaptive" else "")
                            max_error=max(max_error,*(abs(float(row[k])-v) for k,v in zip(e.FIELDS[5:10],expected)))
                            count+=1
        assert next(rows,None) is None and count==12288
        assert max_error<1e-9
        print(f"12,288 metrics rows and all adaptive choices checked; max printed metric error {max_error:.3g}")
if __name__=="__main__":
    verify()
