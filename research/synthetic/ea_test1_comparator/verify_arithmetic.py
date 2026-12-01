"""Independent integer-picometer recalculation of the tabulated contrasts."""
import csv, io, json, sys
from fractions import Fraction
from zipfile import ZipFile

out, reduced, result = sys.argv[1:]
with ZipFile(out) as z:
    raw = z.read("model/native/res/c.stage").decode()
with open(reduced) as f:
    a=list(csv.DictReader(f))
ledger=[line.split() for line in raw.split("Time; stages 1 to 2\n",1)[1].strip().splitlines()]
assert len(ledger)==len(a)==1201
expect=json.load(open(result))["probes"]
for idx,(x,bed) in enumerate([(400,"9.98432"),(600,"10.01572")],1):
    q=expect[str(x)]
    left=[]; right=[]; signed={}
    for i,(r,l) in enumerate(zip(a,ledger)):
        assert Fraction(l[0])==60*i and int(r["minute"])==i
        own=Fraction(r[f"point{x}_depth_m"])>=Fraction(1,1000)
        fv=Fraction(l[idx])>=Fraction(1,1000)
        if own: left.append(i)
        if fv: right.append(i)
        if own and fv:
            err=(Fraction(r[f"point{x}_stage_m"])-Fraction(bed)-Fraction(l[idx]))*10**12
            assert err.denominator==1
            signed[i]=int(err)
    mag=max(map(abs,signed.values()))
    assert [q[k] for k in ("reduced_first_min","fv1_first_min","reduced_wet_minutes","fv1_wet_minutes","joint_wet_minutes",
            "joint_max_first_min")]==[left[0],right[0],len(left),len(right),len(signed),next(i for i in signed if abs(signed[i])==mag)]
    assert Fraction(q["joint_max_abs_m"])*10**12==mag
    assert Fraction(q["final_signed_reduced_minus_fv1_m"])*10**12==signed[1200]
    assert abs(Fraction(q["joint_mae_m"])-Fraction(sum(map(abs,signed.values())),10**12*len(signed)))<Fraction(1,10**27)
print("Independent fixed-point arithmetic: 2402 exact minute/probe pairs passed")
