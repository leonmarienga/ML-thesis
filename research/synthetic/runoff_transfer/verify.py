"""Independent matrix least squares and convolution replay of the saved outcomes."""
import csv
import hashlib
import numpy as np

def points(namespace, n):
    vals = np.array([[int(h[i:i+4], 16)/65535. for i in range(0,64,4)]
        for h in (hashlib.sha256(f"runoff-fiction-v1/{namespace}/{j}".encode()).hexdigest()
                  for j in range(n))])
    w = vals[:,0]
    rain = (3+19*vals[:,2,None]) * vals[:,3:9]**2 * (.75+.5*vals[:,9:15])
    return rain, w, vals[:,1]

def calc(rain, w, hidden, domain):
    cumulative = rain.cumsum(axis=1)-rain
    # Independent direct convolution of excess rainfall and reservoir impulse kernels.
    if domain == "physics":
        threshold, a, f, s = (4-2*w[:,None]), 1, .42, .42
    else:
        if domain == "loss_shift":
            threshold = np.maximum(.3,9-3.2*w[:,None]+1.2*hidden[:,None]-.06*cumulative)
        else:
            threshold = np.maximum(.3,6-3.9*w[:,None]+1.2*hidden[:,None]-.09*cumulative)
        a,f,s = (.22,.42,.09) if domain=="routing_shift" else (.65,.52,.18)
    x = np.maximum(0,rain-threshold)
    t = np.arange(12)
    kernel = a*f*(1-f)**t+(1-a)*s*(1-s)**t
    q = np.array([np.convolve(y,kernel)[:12] for y in x])
    remaining = np.sum(x*(a*(1-f)**(12-np.arange(6))+(1-a)*(1-s)**(12-np.arange(6))), axis=1)
    np.testing.assert_allclose(x.sum(axis=1), q.sum(axis=1)+remaining, rtol=0, atol=1e-11)
    return q.max(axis=1)

def X(rr,w):
    return np.stack((np.ones(len(w)),rr.sum(axis=1)/30,rr.max(axis=1)/15,w),axis=1)

def regression(a,b):
    penalty=np.diag([0.,1.,1.,1.])
    return np.linalg.lstsq(np.vstack((a,penalty)),np.r_[b,np.zeros(4)],rcond=None)[0]

def key(row):
    return int(row["seed"]),int(row["n"]),row["domain"],row["subset"]

rr,ww,zz=points("held",256)
hold_x=X(rr,ww)
hold_prior=calc(rr,ww,zz,"physics")
held={d:calc(rr,ww,zz,d) for d in ("nominal","loss_shift","routing_shift")}
with open("per_seed.csv",newline="") as f:
    rows=list(csv.DictReader(f))
ledger={key(r):r for r in rows}
assert len(ledger)==len(rows)==216
max_delta=0.
for seed in range(12):
    a,b,c=points(f"train/{seed}",128)
    tx=X(a,b)
    y=np.log1p(calc(a,b,c,"nominal"))
    errors=y-np.log1p(calc(a,b,c,"physics"))
    for n in (8,32,128):
        lp=np.log1p(hold_prior)
        est=(hold_prior,
             np.maximum(0,np.expm1(lp+errors[:n].mean())),
             np.maximum(0,np.expm1(hold_x@regression(tx[:n],y[:n]))),
             np.maximum(0,np.expm1(lp+hold_x@regression(tx[:n],errors[:n]))))
        for d,truth in held.items():
            for sub,mask in (("all",ww>=0),("wet",ww>=.75)):
                row=ledger[seed,n,d,sub]
                actual=np.abs(np.array(est)[:,mask]-truth[mask]).mean(axis=1)
                assert int(row["count"])==int(mask.sum())
                observed=[float(row[k]) for k in ("physics","scale_only","direct","residual","residual_minus_direct")]
                delta=max(abs(np.r_[actual,actual[-1]-actual[-2]]-observed))
                max_delta=max(max_delta,delta)
                assert delta<5.001e-10
# Independently reconstruct summary from the retained decimal groups.
with open("summary.csv",newline="") as f:
    ss=list(csv.DictReader(f))
assert len(ss)==18
for r in ss:
    selection=[x for x in rows if (x['n'],x['domain'],x['subset'])==(r['n'],r['domain'],r['subset'])]
    assert len(selection)==12
    for method in ("physics","scale_only","direct","residual","residual_minus_direct"):
        vals=[float(x[method]) for x in selection]
        assert abs(np.median(vals)-float(r[method+"_median"]))<5.001e-7
        if method=="residual_minus_direct":
            assert sum(v<0 for v in vals)==int(r["delta_wins"])
            assert abs(min(vals)-float(r["delta_min"]))<5.001e-7
            assert abs(max(vals)-float(r["delta_max"]))<5.001e-7
print(f"216 full cells and 18 summaries matched independent convolution/ridge; max recorded rounding difference {max_delta:.3g}")
