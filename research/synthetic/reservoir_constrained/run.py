"""New bounded fictional identification experiment. No data or process imports."""
from itertools import product
import csv
import os
from pathlib import Path
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["OMP_NUM_THREADS"]="1"
import numpy as np

H=12
SLICES=("nominal","shifted")
REGIMES=("linear","saturating","two_store","unmetered")
METHODS=("ridge","projected_ridge","prior_ridge","constrained_linear","constrained_storage")
RATES=(.05,.10,.15,.20,.25,.30,.35,.40,.45,.50,.55,.60,.65,.70,.75)
SLOPES=(0,.025,.05,.075,.10,.125,.15,.175,.20)
GRID=list(product(SLOPES,RATES))
METRICS=("mae","peak_err","model_overdraw","truth_overdraw","peak_step_err")
FIELDS=("rep","regime","scenario","method",*METRICS,"rate","slope")

def fixture(seed,rg,n,dist,noise):
    z=np.random.default_rng(seed)
    amp=z.uniform(.4,2.1,n)*(2.15 if dist else 1.)
    ini=z.uniform(.1,2.,n)*(1.7 if dist else 1.)
    time=np.arange(H)
    center=z.integers(1,8,n)
    width=z.uniform(.6,2.1,n)
    rain=(z.uniform(0,.22,(n,H))+amp[:,None]*
          np.exp(-((time-center[:,None])/width[:,None])**2/2))
    a,b=ini*.65,ini*.35
    stock=ini.copy()
    total=np.zeros(n)
    out=[]
    for t,r in enumerate(rain.T):
        hidden=.90*(t>=3) if rg==3 else 0
        total+=r+hidden
        if rg==2:
            split=.18+.62*r/(1+r)
            a+=r*split
            b+=r*(1-split)
            q=a*.57+b*.11
            a*=.43
            b*=.89
            stock=a+b
        else:
            stock+=r+hidden
            f=(.35 if rg==0 else .13+.65*stock/(stock+2.4) if rg==1 else .31)
            q=stock*f
            stock-=q
        out.append(q)
    q=np.asarray(out).T
    assert np.max(abs(ini+total-q.sum(axis=1)-stock))<1e-12
    if noise:
        q+=z.normal(0,.10,q.shape)
    return rain,ini,q

def regressors(r,ini):
    lag=np.arange(H)[:,None]-np.arange(H)
    return np.concatenate((np.where(lag>=0,r[:,np.maximum(lag,0)],0),
                           ini[:,None,None]*np.eye(H)),axis=2)

def fit(x,y,prior=None):
    x=x.reshape(-1,2*H)
    y=y.flatten()
    w=64 if prior is not None else 0
    return np.linalg.solve(x.T@x+(1+w)*np.eye(2*H), x.T@y+(w*prior if w else 0))

def projection(pred,r,ini):
    stock=ini.copy()
    out=[]
    for estimate,inflow in zip(pred.T,r.T):
        stock+=inflow
        q=np.minimum(np.maximum(estimate,0),stock)
        out.append(q)
        stock-=q
    return np.asarray(out).T

def physical(r,ini,rate,slope):
    stock=ini.copy()
    out=[]
    for inflow in r.T:
        stock+=inflow
        q=stock*np.minimum(rate+slope*stock,.90)
        out.append(q)
        stock-=q
    return np.asarray(out).T

def fit_physics(r,ini,y):
    losses=[(float(abs(physical(r,ini,rate,slope)-y).mean())+.05*slope,
             slope,rate) for slope,rate in GRID]
    return [min(e for e in losses if e[1]==0)[1:], min(losses)[1:]]

def score(p,y,r,ini):
    budget=ini[:,None]+np.cumsum(r,axis=1)
    return (abs(p-y).mean(),abs(p.max(1)-y.max(1)).mean(),
            np.mean((np.cumsum(p,axis=1)-budget).max(1)>1e-10),
            np.mean((np.cumsum(y,axis=1)-budget).max(1)>1e-10),
            abs(p.argmax(1)-y.argmax(1)).mean())

def main():
    with Path("repeats.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(FIELDS)
        for rep in range(10):
            r,ini,y=fixture([26120116,rep,0],0,256,0,False)
            source=fit(regressors(r,ini),y)
            for k,rg in enumerate(REGIMES):
                r,ini,y=fixture([26120116,rep,1,k],k,4,0,True)
                x=regressors(r,ini)
                local,prior=fit(x,y),fit(x,y,source)
                options=fit_physics(r,ini,y)
                for d,scenario in enumerate(SLICES):
                    r,ini,y=fixture([26120116,rep,2,k,d],k,48,d,False)
                    held_x=regressors(r,ini)
                    lr=held_x@local
                    views=[lr,projection(lr,r,ini),held_x@prior]+[physical(r,ini,a,b) for b,a in options]
                    knobs=[("","")]*3+[(a,b) for b,a in options]
                    for m,p,(a,b) in zip(METHODS,views,knobs):
                        w.writerow((rep,rg,scenario,m,*(f"{v:.12f}" for v in score(p,y,r,ini)),a,b))
if __name__=="__main__":
    main()
