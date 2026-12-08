"""Recurrence in remaining integer stock; independent of path-product enumerator."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
DIR=Path(__file__).resolve().parent

def packet_score(x,y,a,b):
    # Integer comparison avoids floating-point ties.
    if x*b<=y*a: return Q(x,a)
    return Q(y,b)

def solve(cases,catalog,initial,known,terminal):
    states={initial:(1,Q(0),Q(0))}
    for case, idx in zip(cases,range(len(cases))):
        if idx in known:
            x,y=known[idx]; valid=[(x+y,packet_score(x,y,*case["need"]))]
        else:
            valid=catalog[idx]
        new={}
        for opening, triple in states.items():
            n,l,h=triple
            for fee,val in valid:
                close=opening-fee
                if close<0: continue
                prev=new.get(close)
                new[close]=(n,l+val,h+val) if prev is None else (n+prev[0],min(l+val,prev[1]),max(h+val,prev[2]))
        states=new
    if not states: raise ValueError("Empty known support")
    broad=sum(x[0] for x in states.values()), min(x[1] for x in states.values()), max(x[2] for x in states.values())
    narrow=broad if terminal is None else states.get(terminal)
    return broad,narrow

def main(result):
    saved=json.loads(result.read_text())
    bank=json.loads((DIR/"FIXTURE.json").read_text())
    cases=bank["cases"]
    catalog=[]
    for case in cases:
        valid=[]
        for debit in range(sum(case["cap"])+1):
            for a in range(max(0,debit-case["cap"][1]),min(debit,case["cap"][0])+1):
                valid.append((debit,packet_score(a,debit-a,*case["need"])))
        catalog.append(valid)
    assertions=0
    p=saved["planned_packets_per_arm"]
    assert p==6
    truth=Q(saved["fictional_truth_contrast"])
    assert sum((1 if r["arm"]=="hybrid" else -1)*sum(packet_score(*ship,*c["need"]) for ship,c in zip(r["plans"],cases)) for r in bank["sessions"].values())==truth*p
    assert tuple(o["mask"] for o in saved["results"])==tuple(m["name"] for m in bank["masks"])
    for row,mask in zip(saved["results"],bank["masks"]):
        lows=[Q(0)]*3; highs=[Q(0)]*3
        missing_receipt=[]
        for sid,session in bank["sessions"].items():
            allplans=session["plans"]
            hidden=set(mask["hide"].get(sid,[]))
            known={i:v for i,v in enumerate(allplans) if i not in hidden}
            remaining=bank["stock"]-sum(sum(s) for s in allplans)
            terminal=None if sid in mask.get("omit_receipt",[]) else mask.get("override_receipt",{}).get(sid,remaining)
            broad,narrow=solve(cases,catalog,bank["stock"],known,terminal)
            if narrow is None: missing_receipt.append(sid)
            if terminal is None: assert narrow==broad
            if narrow: assert narrow[0]<=broad[0] and broad[1]<=narrow[1]<=narrow[2]<=broad[2]
            receipt=row["session_support"][sid]
            assert receipt==(dict(hidden=len(hidden),receipt_present=terminal is not None,budget_paths=broad[0],receipt_paths=narrow[0] if narrow else 0))
            k=sum(packet_score(*q,*cases[i]["need"]) for i,q in known.items())
            for j,support in enumerate([(0,k,k+len(hidden)),broad,narrow]):
                if support is None: continue
                if session["arm"]=="hybrid":
                    lows[j]+=support[1];highs[j]+=support[2]
                else:
                    lows[j]-=support[2];highs[j]-=support[1]
            assertions+=4
        assert missing_receipt==row["inconsistent_receipt_sessions"]
        for j,key in enumerate(["box","budget","receipt"]):
            if j==2 and missing_receipt:
                assert row[key] is None
                continue
            low,high=lows[j]/p,highs[j]/p
            assert low<=truth<=high
            assert row[key]==dict(bounds=[str(low),str(high)],width=str(high-low),
                                  sign=("positive" if low>0 else ("negative" if high<0 else "permits_zero")))
            assertions+=3
    print(json.dumps({"methods":"remaining-stock dynamic program","checked_masks":6,"session_mask_cells":24,
                      "field_comparisons":assertions,"fictional_only":True,"invalid_receipt_refused":True},sort_keys=True))
if __name__=="__main__":main(Path(sys.argv[1]))
