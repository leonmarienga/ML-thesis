"""Enumerate bounded fictional missing-commitment contrasts. Never emit completions."""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def points(plan, case):
    return min(F(x,d) for x,d in zip(plan,case["need"]))

def build_view(bank, mask):
    view={}
    for key,row in bank["sessions"].items():
        hidden=set(mask["hide"].get(key,()))
        visible=[None if i in hidden else p for i,p in enumerate(row["plans"])]
        if key in mask.get("override_receipt",{}):
            receipt=mask["override_receipt"][key]
        elif key in mask.get("omit_receipt",[]):
            receipt=None
        else:
            # The simulator instruments the stock counter before masking its
            # separate dispatch export. No future truth is sent to enumeration.
            receipt=bank["stock"]-sum(sum(x) for x in row["plans"])
        view[key]=(row["arm"],visible,receipt)
    return view

def enumerate_session(cases, stock, plans, receipt):
    choices=[]
    for case,plan in zip(cases,plans):
        entries=[tuple(plan)] if plan is not None else list(product(*(range(c+1) for c in case["cap"])))
        assert all(len(x)==2 and all(type(a) is int and 0<=a<=b for a,b in zip(x,case["cap"])) for x in entries)
        choices.append(entries)
    all_score=[]
    close_score=[]
    for path in product(*choices):
        left=stock-sum(sum(p) for p in path)
        if left<0: continue
        # No replenishment and nonnegative shipments imply every prefix was feasible.
        score=sum((points(p,c) for p,c in zip(path,cases)),F())
        all_score.append(score)
        if receipt is None or left==receipt:
            close_score.append(score)
    assert all_score
    return all_score,close_score

def contrast(rows, per_arm):
    hi_lo=[F(),F()]
    for arm,lo,hi in rows:
        if arm=="hybrid":
            hi_lo[0]+=lo
            hi_lo[1]+=hi
        else:
            assert arm=="unaided"
            hi_lo[0]-=hi
            hi_lo[1]-=lo
    return [b/per_arm for b in hi_lo]

def width_and_sign(interval):
    if interval is None: return None
    l,h=interval
    return dict(bounds=list(map(str,interval)),width=str(h-l),
                sign="positive" if l>0 else ("negative" if h<0 else "permits_zero"))

def main():
    bank=json.loads((ROOT/"FIXTURE.json").read_text())
    cases,stock=bank["cases"],bank["stock"]
    per_arm=len(cases)*sum(row["arm"]=="hybrid" for row in bank["sessions"].values())
    assert per_arm==len(cases)*sum(row["arm"]=="unaided" for row in bank["sessions"].values())==6
    for case in cases:
        assert all(type(n) is int and n>0 and type(c) is int and 0<=c<=n for c,n in zip(case["cap"],case["need"]))
    sums=[(r["arm"],sum(points(p,c) for p,c in zip(r["plans"],cases)))
          for r in bank["sessions"].values()]
    truth=contrast([(a,s,s) for a,s in sums],per_arm)[0]
    output=[]
    for mask in bank["masks"]:
        box=[]; budget=[]; receipt=[]
        session_counts={}
        invalid=[]
        for session,(arm,plans,ending) in build_view(bank,mask).items():
            lo=sum((points(p,c) for p,c in zip(plans,cases) if p is not None),F())
            hidden=plans.count(None)
            box.append((arm,lo,lo+hidden))
            loose,tight=enumerate_session(cases,stock,plans,ending)
            budget.append((arm,min(loose),max(loose)))
            if tight: receipt.append((arm,min(tight),max(tight)))
            else: invalid.append(session)
            if ending is None:
                assert tight==loose
            session_counts[session]={"hidden":hidden,"budget_paths":len(loose),"receipt_paths":len(tight),
                                     "receipt_present":ending is not None}
        box_interval=contrast(box,per_arm)
        budget_interval=contrast(budget,per_arm)
        receipt_interval=None if invalid else contrast(receipt,per_arm)
        assert box_interval[0]<=budget_interval[0]<=truth<=budget_interval[1]<=box_interval[1]
        if receipt_interval is not None:
            assert budget_interval[0]<=receipt_interval[0]<=truth<=receipt_interval[1]<=budget_interval[1]
        output.append(dict(mask=mask["name"],box=width_and_sign(box_interval),budget=width_and_sign(budget_interval),
                           receipt=width_and_sign(receipt_interval),inconsistent_receipt_sessions=invalid,
                           session_support=session_counts))
    print(json.dumps(dict(fictional_truth_contrast=str(truth),planned_packets_per_arm=per_arm,results=output),
                     indent=2,sort_keys=True))

if __name__=="__main__": main()
