"""Use separate augmented least squares and explicit averaging."""
import csv, itertools, math, sys
import numpy as np
import experiment as canonical

def least(obs,y):
    p=obs.shape[1]; q=y.shape[1]
    m=np.column_stack((np.ones(obs.shape[0]),obs))
    regular=np.column_stack((np.zeros(p),2*np.eye(p)))
    x=np.concatenate((m,regular))
    result=np.vstack((y,np.zeros((p,q))))
    return np.linalg.lstsq(x,result,rcond=None)[0]
def template(obs,j):
    ref=canonical.T
    den=sum(ref[k]**2 for k in j)
    return np.stack([ref*sum(v*ref[k] for v,k in zip(row,j))/den for row in obs])
def predictor(yy,xx,z,j,kind):
    XX=np.column_stack((np.ones(len(z)),z))
    if kind=='linear':
        pp=[]
        for a in z:
            each=[]
            for k in range(17):
                i=next((i for i,q in enumerate(j) if q>=k),len(j))
                if i==0: value=a[0]
                elif i==len(j): value=a[-1]
                else:
                    t=(k-j[i-1])/(j[i]-j[i-1])
                    value=a[i-1]*(1-t)+a[i]*t
                each.append(value)
            pp.append(each)
        p=np.array(pp)
    elif kind=='template':p=template(z,j)
    elif kind=='direct':p=XX@least(xx,yy)
    elif kind=='hybrid':p=template(z,j)+XX@least(xx,yy-template(xx,j))
    else:raise ValueError(kind)
    p[p<0]=0;p[:,j]=z
    return p

held=canonical.draw(80211,64)
by_key={}
for seed in range(220,228):
    yt,xt=canonical.fields(canonical.draw(seed,128),'nominal')
    for n,law,(mask,j) in itertools.product((8,32,128),canonical.LAWS,canonical.MASKS.items()):
        y,x=canonical.fields(held,law)
        for kind in canonical.METHODS:
            p=predictor(yt[:n],xt[:n,j],x[:,j],j,kind)
            d=[max(a)-max(b) for a,b in zip(p,y)]
            miss=[abs(a[k]-b[k]) for a,b in zip(p,y) for k in range(17) if k not in j]
            by_key[str(seed),str(n),law,mask,kind]=(math.fsum(miss)/len(miss),math.fsum(map(abs,d))/len(d),math.fsum(d)/len(d))
seen=set()
with open(sys.argv[1]) as f:
    for r in csv.DictReader(f):
        k=tuple(r[key] for key in canonical.FIELDS[:5])
        assert k not in seen and r['nheld']=='64'
        got=tuple(float(r[key]) for key in canonical.FIELDS[6:])
        assert all(abs(a-b)<6e-11 for a,b in zip(got,by_key[k])),(k,got,by_key[k])
        seen.add(k)
assert seen==set(by_key)
print(f'PASS {len(seen)} seed-mask-law-support-method rows; augmented SVD fits and elemental losses match.')
