import csv
from pathlib import Path
import sys
import numpy as np

X=np.linspace(-1,1,17,dtype=float)
T=np.cos(np.pi*X/2)**2
MASKS={'spread':[2,6,10,14], 'edge':[0,2,14,16]}
LAWS=('nominal','offcenter','concealed_core')
NTRAIN=(8,32,128)
SEEDS=tuple(range(220,228))
METHODS=('linear','template','direct','hybrid')
FIELDS=('seed','ntrain','law','mask','method','nheld','missing_mae','peak_mae','peak_bias')
def draw(seed,n):
    r=np.random.default_rng(seed)
    return (r.uniform(1.4,5.8,(n,1)),r.uniform(-.25,.25,(n,1)),
            r.uniform(.12,.55,(n,1)),r.uniform(.65,1.55,(n,1)),r.choice([-1,1],(n,1)),
            r.uniform(1.5,4.8,(n,1)),r.uniform(.085,.14,(n,1)),r.normal(0,.12,(n,17)))
def fields(p,law):
    amp,skew,floor,side,direction,core,width,noise=p
    if law=='nominal': y = floor+amp*T*(1+skew*X)+.10*side*np.cos(np.pi*X/2)**4
    elif law=='offcenter': y = floor+.60*amp*T*(1+skew*X)+core*np.exp(-((X-.36*direction)/(.64*width+0.10))**2)
    elif law=='concealed_core': y = floor+.50*amp*T*(1+skew*X)+core*np.exp(-(X/width)**2)
    else: raise ValueError(law)
    return y, np.maximum(y+noise,0.)
def fit(x,y):
    meanx=x.mean(0); meany=y.mean(0)
    z=x-meanx
    w=np.linalg.solve(z.T@z+4*np.eye(x.shape[1]), z.T@(y-meany))
    return w, meany-meanx@w
def design(z,idx):
    return (z@T[idx]/(T[idx]@T[idx]))[:,None]*T
def predict(yt,xt,observed,idx):
    w,b=fit(xt,yt)
    rw,rb=fit(xt,yt-design(xt,idx))
    base=design(observed,idx)
    preds=(np.array([np.interp(X,X[idx],v) for v in observed]),
           base.copy(), observed@w+b, base+observed@rw+rb)
    for name,P in zip(METHODS,preds,strict=True):
        P=np.maximum(0,P)
        P[:,idx]=observed
        yield name,P
def experiment():
    held=draw(80211,64)
    for seed in SEEDS:
        y_train,x_train=fields(draw(seed,128),'nominal')
        for n in NTRAIN:
            for law in LAWS:
                y,x=fields(held,law)
                for mask,idx in MASKS.items():
                    keep=np.ones(17,dtype=bool);keep[idx]=False
                    for method,p in predict(y_train[:n],x_train[:n,idx],x[:,idx],idx):
                        d=p.max(1)-y.max(1)
                        m=(np.abs((p-y)[:,keep]).mean(),np.abs(d).mean(),d.mean())
                        yield (seed,n,law,mask,method,len(y),*(f'{v:.10f}' for v in m))
if __name__=='__main__':
    with Path(sys.argv[1]).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(FIELDS)
        w.writerows(experiment())
