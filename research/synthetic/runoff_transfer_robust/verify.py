"""Independent impulse convolution and SVD least-squares verifier."""
import csv,hashlib,struct,sys
from itertools import product
from pathlib import Path
import numpy as np

MODES=("nominal","loss_shift","routing_shift","joint")
METHODS=("direct","physics","fixed_residual","feature_prior","nominal_blend","stress_blend")
RATIOS=np.arange(5,dtype=float)/4
mass=0.
def make(key,modes):
    global mass
    h=hashlib.sha256(("runoff-fiction-v1/robust-offset-v1/"+key).encode()).digest()
    u=np.array(struct.unpack(">16H",h),dtype=float)/65535
    w,z=u[:2]
    rain=np.r_[(3+19*u[2])*(u[3:9]**2)*(.75+.5*u[9:15]),np.zeros(6)]
    cumulative=np.cumsum(np.r_[0.,rain[:-1]])
    X=np.array((1.,rain.sum()/30,rain.max()/15,w))
    results={}
    for mode in modes+("physics",):
        if mode=="physics":
            loss=4-2*w; terms=((1.,.42),)
        else:
            loss=(np.maximum(.3,9-3.2*w+1.2*z-.06*cumulative) if mode in {"loss_shift","joint"}
                  else np.maximum(.3,6-3.9*w+1.2*z-.09*cumulative))
            terms=((.22,.42),(.78,.09)) if mode in {"routing_shift","joint"} else ((.65,.52),(.35,.18))
        e=np.maximum(0,rain-loss)
        # The outlet is the causal convolution of effective rain and each
        # linear reservoir's analytical impulse response. Track its tail.
        discharge=np.zeros(12); store=0.
        for frac,k in terms:
            discharge+=np.convolve(e,frac*k*(1-k)**np.arange(12))[:12]
            store+=frac*np.dot(e,(1-k)**np.arange(12,0,-1))
        mass=max(mass,abs(rain.sum()-(rain-e).sum()-discharge.sum()-store))
        results[mode]=discharge.max()
    return X,np.log1p(results["physics"]),[results[d] for d in modes]
def batch(keys,modes):
    return (np.array(a) for a in zip(*(make(k,modes) for k in keys)))
def ridge(X,y):
    reg=np.diag(np.r_[0.,np.ones(X.shape[1]-1)])
    return np.linalg.lstsq(np.vstack((X,reg)),np.r_[y,np.zeros(X.shape[1])],rcond=None)[0]
def positive(x):
    return np.maximum(0,np.expm1(x))
with open(sys.argv[1]) as fh:
    rr=list(csv.DictReader(fh))
keys={(int(r["seed"]),int(r["n"]),r["domain"]):r for r in rr}
assert len(keys)==len(rr)==96 and set(keys)==set(product(range(12),(8,32),MODES))
ht,hl,hy=batch((f"production/{i}" for i in range(256)),MODES)
max_error=0.
count=0
for s in range(12):
    vt,vl,vy=batch((f"selection/{s}/{i}" for i in range(48)),MODES[:3])
    assert vy.shape==(48,3)
    tx,tl,ty=batch((f"estimation/{s}/{i}" for i in range(32)),MODES[:1])
    for n in (8,32):
        y=np.log1p(ty[:n,0]); x=tx[:n]; l=tl[:n]
        d=ridge(x,y)
        f=ridge(x,y-l)
        a=ridge(np.c_[x,l],y)
        valid_direct=vt@d
        valid_adjusted=vl+vt@f
        blend_grid=(1-RATIOS[:,None])*valid_direct[None,:]+RATIOS[:,None]*valid_adjusted[None,:]
        err=np.abs(positive(blend_grid)[:,:,None]-vy[None,:,:]).mean(axis=1)
        nominal,stress=int(err[:,0].argmin()),int(err.max(axis=1).argmin())
        fin_direct=ht@d; fin_adjusted=hl+ht@f
        predictions=np.column_stack((fin_direct,hl,fin_adjusted,np.c_[ht,hl]@a,
            (1-RATIOS[nominal])*fin_direct+RATIOS[nominal]*fin_adjusted,
            (1-RATIOS[stress])*fin_direct+RATIOS[stress]*fin_adjusted))
        mae=np.abs(positive(predictions)[:,:,None]-hy[:,None,:]).mean(axis=0)
        for k,domain in enumerate(MODES):
            r=keys[s,n,domain]
            assert (float(r["alpha_nominal"]),float(r["alpha_stress"]))==(RATIOS[nominal],RATIOS[stress])
            assert abs(float(r["feature_physics_coef"])-a[-1])<5.1e-10
            for j,m in enumerate(METHODS):
                e=abs(float(r[m])-mae[j,k])
                assert e<5.1e-10,(s,n,domain,m,e)
                max_error=max(max_error,e)
                count+=1
assert count==576 and mass<1e-10
print(f"PASS: {count} held MAEs and all recorded alpha selections and fitted coefficients; differences <5.1e-10; independent convolution mass balance <1e-10.")
