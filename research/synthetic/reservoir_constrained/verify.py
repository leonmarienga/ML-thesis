"""Secondary scalar predictor/scorer, augmented regression, and analytical budget lower bound."""
from collections import defaultdict
import csv
import json
from statistics import mean
from run import H, REGIMES, SLICES, METHODS, fixture, np

def rows(r,ini):
    return np.array([[list(s[:j+1][::-1])+[0]*(H-j-1)+[i*int(j==p) for p in range(H)]
                      for j in range(H)] for s,i in zip(r,ini)])
def solve(x,y,prior=None):
    eye=np.eye(2*H)
    A=np.concatenate((x.reshape(-1,2*H),eye))
    b=np.concatenate((y.ravel(),np.zeros(2*H)))
    if prior is not None:
        A=np.concatenate((A,8*eye))
        b=np.concatenate((b,8*prior))
    return np.linalg.lstsq(A,b,rcond=None)[0]
def predict(rr,start,rate,slope,raw=None):
    result=[]
    z=float(start)
    for j,inflow in enumerate(rr):
        available=z+float(inflow)
        v=(available*min(.90,rate+slope*available) if raw is None
           else min(available,max(0,float(raw[j]))))
        assert v>=0 and v<=available+1e-12
        result.append(v)
        z=available-v
    return result
def fit(r,ini,y):
    c=[]
    for b in range(9):
        for a in range(1,16):
            rate=a*.05
            slope=b*.025
            # Match the finite protocol grid's exact declared decimal representations.
            rate=round(rate,2)
            slope=round(slope,3)
            errors=np.asarray([predict(rr,s,rate,slope) for rr,s in zip(r,ini)])-y
            c.append((abs(errors).mean()+.05*slope,slope,rate))
    return (min(e for e in c if e[1]==0)[1:],min(c)[1:])
def metrics(p,y,r,ini):
    def over(q,r,ini):
        return any(float(s+sum(rr[:t+1]))<float(sum(qq[:t+1]))-1e-10
                   for qq,rr,s in zip(q,r,ini) for t in range(H))
    def index(z):
        return max(range(H),key=lambda i:z[i])
    err=mean(abs(float(a)-float(b)) for P,Y in zip(p,y) for a,b in zip(P,Y))
    pk=mean(abs(float(max(P))-float(max(Y))) for P,Y in zip(p,y))
    m=mean(over([q],[rr],[s]) for q,rr,s in zip(p,r,ini))
    t=mean(over([q],[rr],[s]) for q,rr,s in zip(y,r,ini))
    step=mean(abs(index(P)-index(Y)) for P,Y in zip(p,y))
    return (err,pk,m,t,step)
def verify():
    fields=("mae","peak_err","model_overdraw","truth_overdraw","peak_step_err")
    compares=defaultdict(lambda:defaultdict(list))
    lower=defaultdict(list)
    maximum=0.
    count=0
    with open('repeats.csv') as f:
        data=iter(csv.DictReader(f))
        for rep in range(10):
            r,ini,y=fixture([26120116,rep,0],0,256,0,False)
            source=solve(rows(r,ini),y)
            for k,regime in enumerate(REGIMES):
                r,ini,y=fixture([26120116,rep,1,k],k,4,0,True)
                x=rows(r,ini)
                l,s=solve(x,y),solve(x,y,source)
                params=fit(r,ini,y)
                for dist,scenario in enumerate(SLICES):
                    r,ini,y=fixture([26120116,rep,2,k,dist],k,48,dist,False)
                    x=rows(r,ini)
                    raw=x@l
                    # Any predictor with per-step release <= remaining observable water
                    # incurs at least terminal water shortage / hours in trajectory L1 error.
                    deficit=mean(float(max(0,sum(Y)-sum(R)-S)/H) for Y,R,S in zip(y,r,ini))
                    lower[regime,scenario].append(deficit)
                    plans=[raw,[predict(R,S,0,0,P) for P,R,S in zip(raw,r,ini)],x@s]
                    plans.extend([[predict(R,S,rate,slope) for R,S in zip(r,ini)]
                                  for slope,rate in params])
                    for method,p in zip(METHODS,plans):
                        q=next(data)
                        assert [q[a] for a in ('rep','regime','scenario','method')]==[str(rep),regime,scenario,method]
                        if method.startswith("constrained"):
                            slope,rate=params[method=="constrained_storage"]
                            assert (float(q["slope"]),float(q["rate"]))==(slope,rate)
                        vals=metrics(p,y,r,ini)
                        if method in ("projected_ridge","constrained_linear","constrained_storage"):
                            assert vals[0]+1e-12>=deficit and vals[2]==0
                        disk=[float(q[m]) for m in fields]
                        maximum=max(maximum,*(abs(a-b) for a,b in zip(vals,disk)))
                        compares[regime,scenario][method].append(disk)
                        count+=1
        assert next(data,None) is None and count==400 and maximum<1e-8
    summary={}
    for (a,b),methods in compares.items():
        base=methods["ridge"]
        summary[a+"_"+b]={"observable_budget_mae_lower_bound":round(mean(lower[a,b]),9),
            "methods":{m: {**{k:round(mean(a),9) for k,a in zip(fields,zip(*values))},
                             "mae_wins_vs_ridge":sum(a[0]<b[0] for a,b in zip(values,base)),
                             "mae_losses_vs_ridge":sum(a[0]>b[0] for a,b in zip(values,base))}
                       for m,values in methods.items()}}
    return {"verified_rows":count,"maximum_absolute_error":format(maximum,".3g"),
            "new_fictional_fixture":True,"cells":summary}
if __name__=="__main__":
    print(json.dumps(verify(),indent=2,sort_keys=True))
