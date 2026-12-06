"""New toy storms, training-only transfer weights, unseen combined shift."""
from hashlib import sha256
import csv,importlib.util,itertools,sys
from math import log1p,expm1
from pathlib import Path
from statistics import mean
p=Path(sys.argv[1])
assert sha256(p.read_bytes()).hexdigest()=="35e82895beeca3bcf60a705e83436e97783e3c596eb1efa86db40cd0bb27cdf7"
spec=importlib.util.spec_from_file_location("fixed_kernel",p)
m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
DOMAINS=("nominal","loss_shift","routing_shift","joint")
ALPHAS=(0.,.25,.5,.75,1.)
def joint(rain,w,z):
    past=f=s=loss=0.; q=[]
    for r in (*rain,*[0.]*6):
        n=max(0.,r-max(.3,9.-3.2*w+1.2*z-.06*past))
        loss+=r-n; past+=r
        f+=.22*n; s+=.78*n
        y=.42*f+.09*s
        f*=.58; s*=.91; q.append(y)
    return max(q),abs(sum(rain)-loss-f-s-sum(q))
def make(token,domains):
    r,w,z=m.storm("robust-offset-v1/"+token)
    p,r0=m.outlet(r,w,z,"physics")
    q=[joint(r,w,z) if d=="joint" else m.outlet(r,w,z,d) for d in domains]
    assert max(r0,*(v for _,v in q))<1e-10
    return (m.features(r,w),log1p(p),tuple(x for x,_ in q))
def fit(x,y):
    d=len(x[0])
    a=[[sum(r[i]*r[j] for r in x)+(i==j and i>0) for j in range(d)] for i in range(d)]
    b=[sum(r[i]*v for r,v in zip(x,y,strict=True)) for i in range(d)]
    return m.solve(a,b)
def level(v):return max(0.,expm1(v))
held=[make(f"production/{i}",DOMAINS) for i in range(256)]
writer=csv.writer(sys.stdout,lineterminator="\n")
writer.writerow(("seed","n","domain","direct","physics","fixed_residual","feature_prior","nominal_blend",
    "stress_blend","alpha_nominal","alpha_stress","feature_physics_coef"))
for seed,n in itertools.product(range(12),(8,32)):
    train=[make(f"estimation/{seed}/{i}",DOMAINS[:1]) for i in range(n)]
    val=[make(f"selection/{seed}/{i}",DOMAINS[:3]) for i in range(48)]
    x,l,y=zip(*train); y=[log1p(q[0]) for q in y]
    direct=fit(x,y)
    residual=fit(x,[v-lp for v,lp in zip(y,l,strict=True)])
    learned=fit([(*r,lp) for r,lp in zip(x,l,strict=True)],y)
    def raw(r,lp):
        return m.pred(r,direct),lp+m.pred(r,residual),m.pred((*r,lp),learned)
    def scale(a,d,f):
        return level((1-a)*d+a*f)
    def val_loss(a,k):
        return mean(abs(scale(a,m.pred(r,direct),lp+m.pred(r,residual))-t[k]) for r,lp,t in val)
    a_nom=min(ALPHAS,key=lambda a:(val_loss(a,0),a))
    a_rob=min(ALPHAS,key=lambda a:(max(val_loss(a,k) for k in range(3)),a))
    rows=[]
    for r,lp,q in held:
        d,f,g=raw(r,lp)
        pred=(level(d),level(lp),level(f),level(g),scale(a_nom,d,f),scale(a_rob,d,f))
        rows.append(tuple(tuple(abs(h-v) for h in pred) for v in q))
    for k,name in enumerate(DOMAINS):
        mae=[mean(a[k][j] for a in rows) for j in range(6)]
        writer.writerow((seed,n,name,*(f"{v:.9f}" for v in mae),a_nom,a_rob,f"{learned[-1]:.9f}"))
