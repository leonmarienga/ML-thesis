"""Independent manuscript structural check and source numeric witness."""
import csv,hashlib,json,subprocess,sys
from fractions import Fraction as F
from pathlib import Path
parent,revised,evidence=map(Path,sys.argv[1:])
def ast(p):
    return json.loads(subprocess.check_output(["pandoc","-f","markdown","-t","json",str(p)]))["blocks"]
def walk(d):
    if isinstance(d,list):
        for x in d:
            yield from walk(x)
    elif isinstance(d,dict):
        if "t" in d:
            yield d["t"]
        for x in d.values():
            yield from walk(x)
def rows(p):
    with (evidence/p).open() as f:
        return list(csv.DictReader(f))
a,b=ast(parent),ast(revised)
it=iter(b)
assert all(any(x==y for y in it) for x in a)
source=revised.read_text()
assert sum(line.startswith("## Chapter ") for line in source.splitlines())==6
for s in ("### 3.20 ","### 4.20 ","### 5.13 ","## Appendix V ","**Table V1."):
    assert source.count(s)==1
assert sum(x["t"]=="Table" for x in b)==sum(x["t"]=="Table" for x in a)+1
img,math=list(walk(b)).count("Image"),list(walk(b)).count("Math")
assert img==list(walk(a)).count("Image") and math==list(walk(a)).count("Math")
t=rows("research/synthetic/routing_timing/diagnostics.csv")
assert len(t)==96 and sum(len({r[f"event6_lag{i}"] for i in (1,3,5)})>1 for r in t)==73
assert all(len({r[f"{p}{i}"] for i in (1,3,5)})==1 for p in ("event12_lag","max_all_lag") for r in t)
q=rows("research/synthetic/routing_timing/evaluation.csv")
v={(r["rule"],r["regime"]):r for r in q if r["horizon"]=="6" and r["cost"]=="2/5"}
assert max(F(r["loss"]) for (rule,reg),r in v.items() if rule=="nominal_mix")==F(269,720)
assert max(F(r["loss"]) for (rule,reg),r in v.items() if rule=="bounded")==F(73,240)
assert F(v["nominal_mix","nominal"]["loss"])==F(701,2880)
assert [F(v[k,"nominal"]["alert_fraction"]) for k in ("nominal_mix","bounded")]==[F(1,2),F(73,96)]
h=rows("research/streamflow_vintage/shec1_threshold/timings.csv")
assert len(h)==20 and all(r["fc_status"]==r["obs_status"]=="below" for r in h)
assert "15:45:00+00:00 15.93 ft -> 2023-01-09T16:00:00+00:00 16.28 ft" in (evidence/"research/streamflow_vintage/shec1_threshold/control.txt").read_text()
x=json.loads((evidence/"research/followup_20261128/rq5_independent_ai/results.json").read_text())["rows"]
assert len(x)==36 and sum(F(r[-1])>0 for r in x)==10
z=rows("research/synthetic/inventory_reserve/outcomes.csv")
assert len(z)==144
for w in ("1/2","1","2"):
    baseline={(r["stock"],r["first"]):r for r in z if r["priority"]==w and r["rule"]=="myopic"}
    for rule in ("protected","robust"):
        paired=[(r,baseline[r["stock"],r["first"]]) for r in z if r["priority"]==w and r["rule"]==rule]
        assert len(paired)==12 and all(F(x["first_min"])==F(y["first_min"]) for x,y in paired)
        assert sum(F(x["first_delivered"])<F(y["first_delivered"]) for x,y in paired)==5
nom=[r for r in z if r["rule"]=="nominal" and r["priority"]=="1/2"]
bm={(r["stock"],r["first"]):r for r in z if r["rule"]=="myopic" and r["priority"]=="1/2"}
assert len(nom)==12
for k,wanted in (("utility_openheavy",F(5,18)),("utility_closedheavy",F(-5,144))):
    assert sum(F(x[k])-F(bm[x["stock"],x["first"]][k]) for x in nom)/12==wanted
p=json.loads((evidence/"research/funding_rl/northridge_inspector/CHECK.json").read_text())
assert p["state_share_citation_page"]==69 and p["pooled_closeout_citation_page"]==71 and p["signed_net_outcomes_admitted"]==0
print(json.dumps(dict(predecessor_blocks=len(a),revised_blocks=len(b),tables=sum(x["t"]=="Table" for x in b),images=img,math=math,
    chapters=6,digest=hashlib.sha256(revised.read_bytes()).hexdigest(),witnesses=[73,20,10,5,0]),sort_keys=True))
