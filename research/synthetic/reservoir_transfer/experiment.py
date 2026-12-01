"""Fixed synthetic mass-balance transfer test, no external data."""
import csv
import io
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

H, REPS, TEST = 12, 8, 64
REGIMES = ("matched_linear", "slow_linear", "nonlinear")
MODELS = ("target_only", "source_only", "fixed_transfer", "adaptive")
RELEASE = (.35,.13)
FIELDS = ("repeat","regime","train_episodes","model","event","mae",
          "peak_error","peak_step_error","budget_excess","negative_fraction","adaptive_transfer")

def episode(seed, regime, noise):
    z = np.random.default_rng(seed)
    spike = z.integers(0, H-3)
    h = np.arange(H)
    rain = z.uniform(0,.24,H) + z.uniform(.3,2.2)*np.exp(
        -.5*((h-spike)/z.uniform(.6,2.7))**2)
    stock = start = z.uniform(0,2)
    q = []
    for inflow in rain:
        water = stock+inflow
        a = (RELEASE[regime] if regime in (0,1)
             else min(.78,max(.08,.07 + .14*water)))
        flow = a*water
        q.append(flow)
        stock = water-flow
        assert stock >= 0 and flow >= 0
    assert abs(start+sum(rain)-sum(q)-stock) < 2e-14
    q = np.array(q)
    t = h[:,None]-h[None,:]
    x = np.column_stack([np.where(t>=0,rain[np.maximum(t,0)],0),
                         np.eye(H)*start])
    return x,q+z.normal(0,noise,H) if noise else q,start+np.cumsum(rain)

def fit(sxx,sxy,prior=None):
    w = 64 if prior is not None else 0
    return np.linalg.solve(sxx+(1+w)*np.eye(2*H),
                           sxy+(w*prior if w else 0))

def metrics(pred,y,budget):
    return (np.mean(abs(pred-y)),abs(np.max(pred)-np.max(y)),
            abs(int(np.argmax(pred))-int(np.argmax(y))),
            max(0,np.max(np.cumsum(pred)-budget)),np.mean(pred<0))

def render():
    b=io.StringIO(newline="")
    out=csv.writer(b,lineterminator="\n")
    out.writerow(FIELDS)
    for r in range(REPS):
        src = [episode([20261201,r,0,i],0,0) for i in range(512)]
        src_x = np.vstack([x for x,_,_ in src])
        src_y = np.concatenate([y for _,y,_ in src])
        prior = fit(src_x.T@src_x,src_x.T@src_y)
        for rg,regime in enumerate(REGIMES):
            training = [episode([20261201,r,1,rg,i],rg,.10) for i in range(16)]
            held = [episode([20261201,r,2,rg,i],rg,0) for i in range(TEST)]
            for local_n in (4,16):
                xs,ys,_ = zip(*training[:local_n])
                xx = np.array([x.T@x for x in xs])
                xy = np.array([x.T@y for x,y in zip(xs,ys)])
                sxx,sxy = np.sum(xx,axis=0),np.sum(xy,axis=0)
                loo = [0.,0.]
                for i,(x,y) in enumerate(zip(xs,ys)):
                    for j,p in enumerate((None,prior)):
                        coef=fit(sxx-xx[i],sxy-xy[i],p)
                        loo[j]+=np.mean(abs(x@coef-y))
                transfer = loo[1] < loo[0]
                target=fit(sxx,sxy)
                fixed=fit(sxx,sxy,prior)
                for method,coef in zip(MODELS,(target,prior,fixed,fixed if transfer else target)):
                    for i,(x,y,budget) in enumerate(held):
                        out.writerow((r,regime,local_n,method,i,
                                      *(f"{z:.12f}" for z in metrics(x@coef,y,budget)),
                                      int(transfer) if method=="adaptive" else ""))
    return b.getvalue()

if __name__=="__main__":
    print(render(),end="")
