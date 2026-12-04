"""Deterministic two-fidelity toy runoff experiment; all forcings fictional."""
from hashlib import sha256
from math import expm1, log1p
import csv
from statistics import mean, median
from pathlib import Path

SIZES = (8, 32, 128)
DOMAINS = ("nominal", "loss_shift", "routing_shift")
METHODS = ("physics", "scale_only", "direct", "residual")
SEEDS = range(12)

def storm(token):
    digest = sha256(("runoff-fiction-v1/" + token).encode()).digest()
    u = [int.from_bytes(digest[i:i+2], "big") / 65535 for i in range(0, 32, 2)]
    wet = u[0]
    hidden = u[1]
    scale = 3 + 19*u[2]
    rain = tuple(scale * u[i]**2 * (0.75 + 0.5*u[i+6]) for i in range(3,9))
    return rain, wet, hidden

def outlet(rain, wet, hidden, domain):
    slow = fast = antecedent = loss = 0.
    series = []
    for pulse in rain + (0.,)*6:
        if domain == "physics":
            threshold, mix, kf, ks = 4-2*wet, 1., .42, .42
        else:
            threshold = max(.3, 6.0-3.9*wet+1.2*hidden-.09*antecedent)
            mix, kf, ks = .65, .52, .18
            if domain == "loss_shift":
                threshold = max(.3, 9.0-3.2*wet+1.2*hidden-.06*antecedent)
            if domain == "routing_shift":
                mix, kf, ks = .22, .42, .09
        runoff = max(0., pulse-threshold)
        loss += pulse - runoff
        fast += runoff*mix
        slow += runoff*(1.-mix)
        qf, qs = fast*kf, slow*ks
        fast -= qf
        slow -= qs
        antecedent += pulse
        series.append(qf+qs)
    residual = abs(sum(rain)-loss-fast-slow-sum(series))
    if any(q < 0 for q in series) or residual > 1e-10:
        raise ValueError("runoff mass balance failed")
    return max(series), residual

def features(rain, wet):
    return (1., sum(rain)/30, max(rain)/15, wet)

def solve(a,b):
    aug = [list(row)+[y] for row,y in zip(a,b,strict=True)]
    n = len(aug)
    for j in range(n):
        i = max(range(j,n), key=lambda i:abs(aug[i][j]))
        aug[i], aug[j] = aug[j], aug[i]
        q = aug[j][j]
        aug[j] = [v/q for v in aug[j]]
        for i in range(n):
            if i != j:
                coef = aug[i][j]
                aug[i] = [x-coef*y for x,y in zip(aug[i],aug[j],strict=True)]
    return tuple(row[-1] for row in aug)

def fit(X, y):
    a = [[sum(x[i]*x[j] for x in X)+(i==j and i>0) for j in range(4)] for i in range(4)]
    b = [sum(x[i]*v for x,v in zip(X,y,strict=True)) for i in range(4)]
    return solve(a,b)

def pred(xs, bet):
    return sum(x*b for x,b in zip(xs,bet,strict=True))

def event(token, domains=DOMAINS):
    rain,w,z = storm(token)
    values = {d: outlet(rain,w,z,d) for d in ("physics",)+domains}
    return features(rain, w), w, values

def run():
    held = [event(f"held/{i}") for i in range(256)]
    max_mass = max(r for _,_, v in held for _,r in v.values())
    rows=[]
    for seed in SEEDS:
        train = [event(f"train/{seed}/{i}", ("nominal",)) for i in range(max(SIZES))]
        max_mass = max(max_mass, *(v[d][1] for _,_,v in train for d in ("physics", "nominal")))
        for n in SIZES:
            X,w,V = zip(*train[:n])
            low = [log1p(v["physics"][0]) for v in V]
            y = [log1p(v["nominal"][0]) for v in V]
            err = [a-b for a,b in zip(y,low,strict=True)]
            scale = mean(err)
            direct, residual = fit(X,y),fit(X,err)
            for dom in DOMAINS:
                all_errors = []
                for x,wet,v in held:
                    p, target = v["physics"][0], v[dom][0]
                    lp = log1p(p)
                    preds = (p, max(0.,expm1(lp+scale)),
                             max(0.,expm1(pred(x,direct))),
                             max(0.,expm1(lp+pred(x,residual))))
                    all_errors.append((wet, tuple(abs(y-target) for y in preds)))
                for subset in ("all", "wet"):
                    selection = [e for w,e in all_errors if subset=="all" or w>=.75]
                    maes = [mean(s) for s in zip(*selection)]
                    rows.append(dict(seed=seed,n=n,domain=dom,subset=subset,count=len(selection),
                                     **{name:f"{v:.9f}" for name,v in zip(METHODS,maes)},
                                     residual_minus_direct=f"{maes[-1]-maes[-2]:.9f}"))
    return rows,max_mass

def write(rows,path):
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        w.writeheader(); w.writerows(rows)

if __name__=="__main__":
    rows,mass=run()
    write(rows,Path("per_seed.csv"))
    summaries=[]
    for n in SIZES:
        for d in DOMAINS:
            for s in ("all","wet"):
                g=[r for r in rows if r["n"]==n and r["domain"]==d and r["subset"]==s]
                cell=dict(n=n,domain=d,subset=s,count=g[0]["count"])
                for k in METHODS+("residual_minus_direct",):
                    v=[float(r[k]) for r in g]
                    cell[k+"_median"]=f"{median(v):.6f}"
                    if k=="residual_minus_direct":
                        cell["delta_min"],cell["delta_max"],cell["delta_wins"]=f"{min(v):.6f}",f"{max(v):.6f}",sum(x<0 for x in v)
                summaries.append(cell)
    write(summaries,Path("summary.csv"))
    print(f"{len(rows)} grouped rows / {len(summaries)} summary rows; max checked mass error={mass:.3g}")
