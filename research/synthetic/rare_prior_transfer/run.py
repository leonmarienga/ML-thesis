"""Enumerate all training counts and both future binary outcomes using fractions."""
import csv
from decimal import Decimal, localcontext
from fractions import Fraction as F
import hashlib
import json
from math import comb
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
ph=hashlib.sha256((here/"PROTOCOL.md").read_bytes()).hexdigest()
assert ph==(here/"protocol.sha256").read_text().split()[0]
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=False)
p0=F(1,20)
rows=[]; by_count=[]
def fmt(x):
    with localcontext() as c:
        c.prec=40
        return format(Decimal(x.numerator)/Decimal(x.denominator),".12f")
for regime,p in [("lower",F(1,200)),("matched",p0),("higher",F(1,5))]:
    for n in (10,60):
        w=min(F(5),F(n,4))
        base=None
        for method,a,b in [("weak",F(1,2),F(1,2)),("fixed_source",F(2),F(38)),
                 ("bounded_source",F(1,2)+w*p0,F(1,2)+w*(1-p0))]:
            sum_probability=F(0);score=F(0);forecast_mean=F(0)
            for k in range(n+1):
                prob=comb(n,k)*p**k*(1-p)**(n-k)
                q=(k+a)/(n+a+b)
                assert 0<q<1
                # Scores paired against each possible independent future observation.
                y0=prob*(1-p)*q*q
                y1=prob*p*(1-q)*(1-q)
                sum_probability+=prob;score+=y0+y1;forecast_mean+=prob*q
                by_count.append(dict(regime=regime,n=n,method=method,s=k,training_count_probability=str(prob),
                    posterior_predictive=str(q),weighted_future_0_brier=str(y0),weighted_future_1_brier=str(y1)))
            assert sum_probability==1
            oracle=p*(1-p)
            assert score>=oracle
            if method=="weak": base=score
            row=dict(regime=regime,target_rate=str(p),n=n,method=method,a=str(a),b=str(b))
            for label,value in (("expected_brier",score),("delta_vs_weak",score-base),("oracle_brier",oracle),
                                ("excess_above_oracle",score-oracle),("forecast_bias",forecast_mean-p)):
                row[label]=str(value);row[label+"_decimal"]=fmt(value)
            rows.append(row)
assert len(rows)==18 and len(by_count)==648
signs={m:{s:sum(1 for r in rows if r["method"]==m and (F(r["delta_vs_weak"])>0)-(F(r["delta_vs_weak"])<0)==d)
          for s,d in [("better",-1),("tied",0),("worse",1)]} for m in ("fixed_source","bounded_source")}
def write(file,data):
    with file.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,list(data[0]),lineterminator="\n");w.writeheader();w.writerows(data)
write(out/"count_ledger.csv",by_count)
write(out/"score_table.csv",rows)
receipt=dict(protocol_sha256=ph,scope="exact fictional iid episode fixture; no external data or fitting",
             forecast_rows=len(rows),count_ledger_rows=len(by_count),sign_counts_vs_weak=signs,
             arithmetic="Fraction enumeration; no approximate or randomized sampling")
(out/"receipt.json").write_text(json.dumps(receipt,indent=2,allow_nan=False)+"\n",encoding="utf-8")
