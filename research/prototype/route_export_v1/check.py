"""Independent Fraction replay for the published fictional route JSON schema."""
from fractions import Fraction as F
import json
import math
from pathlib import Path
import sys

BASE="1516cbebdd6040838bc417b407849196b97b6beb5656f4e54fe54dc753710d01"
STUDY="96db84bff3f642eee52efbfea56a720f00f4e6ef"
MODEL={
    "assessmentUnit":"single dispatch to two fictional zones",
    "quantityUnit":"fictional relief units",
    "zones":[{"id":"A","demand":10},{"id":"B","demand":10}],
    "sharedStock":10, "stockCost":{"protected":2,"contingent":1},"protectedCapPerZone":2,
    "dispatchRecourse":False, "protectedArrivesInAllStates":True,"contingentRequiresLocalRoute":True,
    "halfNeedThreshold":{"numerator":1,"denominator":2},
    "totalCoverage":"total delivered divided by total demand",
    "leastZoneCoverage":"minimum delivered share of the two zone demands",
    "probabilityDenominatorMeaning":"common denominator for all route-state weights",
    "worstSupport":"all allowed joint opening probabilities at fixed route marginals",
    "guaranteeSupport":"all four modeled route states, including zero-weight states",
}
SLOTS=[[False,False],[True,False],[False,True],[True,True]]
STATE=["Neither route opens","Only A opens","Only B opens","Both routes open"]
PLAN=["protectedA","protectedB","contingentA","contingentB"]
POLICIES=["Selected under independence","Selected for worst expected minimum"]
PRESETS={
    (375,375):[[2,2,1,1],[2,2,1,1]],(450,450):[[0,0,5,5],[2,2,1,1]],
    (500,500):[[0,0,5,5],[0,0,5,5]],(500,375):[[0,2,4,2],[0,2,4,2]],
}


def demand(x,message):
    if not x:
        raise ValueError(message)


def same(left,right):
    return json.dumps(left,sort_keys=True)==json.dumps(right,sort_keys=True)


def unique(pairs):
    out={}
    for k,v in pairs:
        demand(k not in out,"Duplicate JSON key")
        out[k]=v
    return out


def load(path):
    return json.loads(Path(path).read_text(),object_pairs_hook=unique,
                      parse_constant=lambda _: (_ for _ in ()).throw(ValueError("Nonfinite JSON")))


def score(payload):
    demand(isinstance(payload,dict) and set(payload)=={
        "fictional","denominator","routeA","routeB","both","scenarioWeights","scenarioOrder",
        "policies","planOrder","studyCommit","schema","baseViewerSha256","model","scenarioOpen"
    },"Unsupported payload fields")
    demand(payload["schema"]=="thesis.fictional-route-comparison.v1" and payload["fictional"] is True,
           "Unknown schema or non-fictional input")
    demand(payload["studyCommit"]==STUDY and payload["baseViewerSha256"]==BASE,"Wrong study provenance")
    demand(same(payload["model"],MODEL),"Unsupported fixture assumptions")
    demand(same(payload["scenarioOpen"],SLOTS) and same(payload["scenarioOrder"],STATE) and
           same(payload["planOrder"],PLAN),"Incorrect route/plan order")
    d,a,b,j=(payload[key] for key in ("denominator","routeA","routeB","both"))
    demand(all(type(v) is int for v in (d,a,b,j)) and d==625 and (a,b) in PRESETS,
           "Unsupported marginal probabilities")
    low,high=max(0,a+b-d),min(a,b)
    demand(low<=j<=high,"Impossible joint opening probability")
    demand(same(payload["scenarioWeights"],[d-a-b+j,a-j,b-j,j]),"Inconsistent route-state weights")
    model=payload["model"]
    demand(isinstance(payload["policies"],list) and len(payload["policies"])==len(POLICIES),
           "Expected two comparison policies")
    need=[z["demand"] for z in model["zones"]]
    half=F(model["halfNeedThreshold"]["numerator"],model["halfNeedThreshold"]["denominator"])

    def expectation(k,values):
        f=F(k,d)
        weights=[1-F(a+b,d)+f,F(a,d)-f,F(b,d)-f,f]
        return 100*sum(w*v for w,v in zip(weights,values,strict=True))

    for i,p in enumerate(payload["policies"]):
        demand(isinstance(p,dict) and set(p)=={"name","plan","metricsPercent"} and p["name"]==POLICIES[i],
               "Wrong policy or policy fields")
        plan=p["plan"]
        demand(same(plan,PRESETS[(a,b)][i]),"Plan does not match the pinned experiment")
        cost=model["stockCost"]
        demand(max(plan[:2])<=model["protectedCapPerZone"] and
               cost["protected"]*sum(plan[:2])+cost["contingent"]*sum(plan[2:])<=model["sharedStock"],
               "Plan exceeds available fictional stock")
        delivered=[[plan[z]+plan[z+2]*int(s[z]) for z in (0,1)] for s in payload["scenarioOpen"]]
        least=[min(F(v,n) for v,n in zip(row,need,strict=True)) for row in delivered]
        expected={
            "min":expectation(j,least),
            "total":expectation(j,[F(sum(row),sum(need)) for row in delivered]),
            "half":expectation(j,[u>=half for u in least]),
            "zero":expectation(j,[u==0 for u in least]),
            "worst":min(expectation(k,least) for k in (low,high)),
            "guarantee":100*min(least),
        }
        reported=p["metricsPercent"]
        demand(isinstance(reported,dict) and reported.keys()==expected.keys(),"Missing or unknown metrics")
        for k,v in reported.items():
            demand(type(v) in (int,float) and math.isfinite(v) and abs(v-float(expected[k]))<1e-10,
                   "Independent re-score differs for "+k)
    return d,a,b,j


if __name__=="__main__":
    if len(sys.argv)<2:
        raise SystemExit("Usage: python -I check.py export.json [export.json ...]")
    for path in sys.argv[1:]:
        try:
            print(Path(path).name,*score(load(path)))
        except (ValueError,TypeError) as err:
            raise SystemExit("Refused: "+Path(path).name+": "+str(err))
