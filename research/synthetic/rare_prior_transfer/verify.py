"""Independent closed-form expectation check; no import of the enumerator."""
import csv
from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import sys

out=Path(sys.argv[1]);here=Path(__file__).resolve().parent
rt=json.loads((out/"receipt.json").read_text())
assert rt["protocol_sha256"]==hashlib.sha256((here/"PROTOCOL.md").read_bytes()).hexdigest()
def read(name):
    with (out/name).open(newline="",encoding="utf-8") as f: return list(csv.DictReader(f))
rates={"lower":F(1,200),"matched":F(1,20),"higher":F(1,5)}
weights={10:(F(5,8),F(23,8)),60:(F(3,4),F(21,4))}
def shapes(method,n): return {"weak":(F(1,2),F(1,2)),"fixed_source":(F(2),F(38)),"bounded_source":weights[n]}[method]
led=defaultdict(dict)
for r in read("count_ledger.csv"):
    key=r["regime"],int(r["n"]),r["method"];k=int(r["s"])
    assert k not in led[key];led[key][k]=r
keys={(reg,n,m) for reg in rates for n in (10,60) for m in ("weak","fixed_source","bounded_source")}
assert set(led)==keys
metrics=read("score_table.csv");signs=defaultdict(lambda:dict(better=0,tied=0,worse=0));checked=set()
with localcontext() as c:
    c.prec=40
    for r in metrics:
        reg,n,m=r["regime"],int(r["n"]),r["method"];key=(reg,n,m)
        assert key not in checked;checked.add(key)
        p=rates[reg]; a,b=shapes(m,n); den=n+a+b
        assert (F(r["target_rate"]),F(r["a"]),F(r["b"]))==(p,a,b)
        bias=(a-p*(a+b))/den
        irreducible=p*(1-p)
        excess=n*irreducible/den**2+bias**2
        score=irreducible+excess
        weak=irreducible+(n*irreducible+(F(1,2)-p)**2)/(n+1)**2
        delta=score-weak
        vals=dict(expected_brier=score,delta_vs_weak=delta,oracle_brier=irreducible,excess_above_oracle=excess,forecast_bias=bias)
        for k,x in vals.items():
            assert F(r[k])==x,(key,k)
            assert r[k+"_decimal"]==format(Decimal(x.numerator)/Decimal(x.denominator),".12f")
        if m!="weak":
            signs[m]["worse" if delta>0 else "better" if delta<0 else "tied"]+=1
        prob=(1-p)**n; all_probs=F(0); all_contributions=F(0)
        assert set(led[key])==set(range(n+1))
        for k in range(n+1):
            z=led[key][k];q=(F(k)+a)/den
            assert F(z["training_count_probability"])==prob
            assert F(z["posterior_predictive"])==q
            y0,y1=(F(z[x]) for x in ("weighted_future_0_brier","weighted_future_1_brier"))
            conditional=irreducible+(q-p)**2
            assert y1/prob/p==(1-q)**2 and (y0+y1)/prob==conditional
            all_probs+=prob;all_contributions+=y0+y1
            prob*=F(n-k,k+1)*p/(1-p)
        assert prob==0 and all_probs==1 and all_contributions==score
assert checked==keys and sum(map(len,led.values()))==648
assert dict(signs)==rt["sign_counts_vs_weak"] and (rt["forecast_rows"],rt["count_ledger_rows"])==(18,648)
print("PASS: independent analytical bias-plus-variance and conditional Brier checks; 18 scores and 648 count rows.")
