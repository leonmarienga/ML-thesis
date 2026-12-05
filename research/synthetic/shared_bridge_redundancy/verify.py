"""Verify enumeration with separate closed form, plus paired study summaries."""
import csv
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

rows=list(csv.DictReader(Path(__file__).with_name("RESULTS.csv").open()))
seen=set()
base={}
compare=Counter()
for r in rows:
    b,a,c,d=map(lambda k:F(r[k]),("bridge","high_feeder","low_feeder","detour"))
    opened,closed=map(lambda k:F(r[k]),("detour_given_open","detour_given_closed"))
    assert b*opened+(1-b)*closed==d
    key=(b,a,c,d,r["dependence"])
    assert (key,r["plan"]) not in seen
    seen.add((key,r["plan"]))
    high,low= b*a if r["plan"]=="bridge" else d,b*c
    both=b*a*c if r["plan"]=="bridge" else b*opened*c
    zero=1-high-low+both
    expected=(high,low,high+low,zero,1-zero-both,both)
    assert expected==tuple(F(r[k]) for k in ("p_high","p_low","mean_zones","p_zero","p_one","p_both"))
    if r["plan"]=="bridge":
        base[key]=expected
    else:
        ref=base[key]
        zero_change=zero-ref[3]
        compare[r["dependence"],"better" if zero_change<0 else "worse" if zero_change>0 else "tie"]+=1
        if b==F("9/10") and a==c==F("9/10") and d==F("3/4"):
            print(f'{r["dependence"]}: detour not served={zero}, both={both}, mean={high+low}; bridge not served={ref[3]}, both={ref[-1]}, mean={ref[2]}')
            if r["dependence"]=="independent":
                linear_loss_delta=ref[2]-(high+low)
                extra_loss_break_even=linear_loss_delta/(ref[3]-zero)
                assert extra_loss_break_even==F('40/41')
                print(f"independent detour: break-even additional all-zero loss {extra_loss_break_even}")
assert len(rows)==216 and len(seen)==216 and len(base)==108
for k,v in sorted(compare.items()):
    print(*k,v)
print("216 exact rows independently checked")
