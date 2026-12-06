"""Generate the exact portable Appendix V evidence notebook."""
from pathlib import Path
import json
intro="""# Appendix V: warning timing and protection of immediate relief
Use the notebook directory as working directory. The five checks keep fictional experiments, authentic retrospective observations and historical accounting descriptions separate. This is not a full model retrain, prospective benchmark, deployed app, warning recommendation, or study of people."""
parts=[
("manifest",r'''
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from fractions import Fraction as F
from collections import Counter
import csv,hashlib,json,subprocess,sys
root=Path("stage").resolve()
pins=dict((p,h) for h,p in (x.split("\t") for x in Path("MANIFEST.tsv").read_text().splitlines()))
assert len(pins)==27
assert {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}==pins.keys()
for p,h in pins.items():
    assert hashlib.sha256((root/p).read_bytes()).hexdigest()==h,p
def rows(p):
    return list(csv.DictReader(p.read_text().splitlines()))
def run(d,script,*args):
    return subprocess.check_output([sys.executable,"-B","-I","-S",script,*map(str,args)],cwd=d)
def scriptsha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
r=root/"research"
print("Verified 27 exact local input files; no outcome, funding microdata, participant or external data requested.")
'''),
("routing",r'''
p=r/"synthetic/routing_timing"
with TemporaryDirectory() as td:
    clean=Path(td)/"routing"
    copytree(p,clean)
    run(clean,"study.py")
    for f in ("evaluation.csv","diagnostics.csv"):
        assert (clean/f).read_bytes()==(p/f).read_bytes()
    print(run(clean,"verify.py").decode().strip())
d=rows(p/"diagnostics.csv")
assert len(d)==96
assert [sum(len({x[f"event{w}_lag{i}"] for i in (1,3,5)})>1 for x in d) for w in (6,12)]==[73,0]
assert all(len({x[f"max_all_lag{i}"] for i in (1,3,5)})==1 for x in d)
print("Same full-period peak everywhere; 73 six-hour changed answers and no twelve-hour changed answers.")
'''),
("gauge",r'''
p=r/"streamflow_vintage/shec1_threshold"
assert run(p,"audit.py",p.parent/"rvf_bulletin")== (p/"timings.csv").read_bytes()
assert run(p,"control.py")== (p/"control.txt").read_bytes()
assert len(rows(p/"timings.csv"))==20
assert all(x["fc_status"]==x["obs_status"]=="below" for x in rows(p/"timings.csv"))
print("20 complete retrospective pairs without sampled threshold events; neither warning sensitivity nor receipt verified.")
print((p/"control.txt").read_text().strip())
print("The positive observation-only control was selected with a published crest and has no paired forecast.")
'''),
("airollout",r'''
p=r/"followup_20261128/rq5_independent_ai"
scorer=p.parent/"rq5_common_score/score_dispatch.py"
assert run(p,"rollout.py",scorer)==(p/"results.json").read_bytes()
print(run(p,"verify.py",p/"results.json").decode().strip())
a=json.loads((p/"results.json").read_text())["rows"]
assert Counter(F(x[-1]) for x in a)=={F(0):26,F(1,4):4,F(1,2):6}
print("26 equal fictional paths, 10 with an advantage for the separate future-informed bound. No human comparison result.")
'''),
("reserve",r'''
p=r/"synthetic/inventory_reserve"
prior=r/"followup_20261128/rq5_independent_ai/rollout.py"
assert run(p,"study.py",scorer,prior)==(p/"outcomes.csv").read_bytes()
print(run(p,"verify.py",p/"outcomes.csv").decode().strip())
under=[x for x in rows(p/"outcomes.csv") if x["priority"]=="1/2"]
b={(x["stock"],x["first"]):x for x in under if x["rule"]=="myopic"}
def pairs(rule):
    return [(x,b[x["stock"],x["first"]]) for x in under if x["rule"]==rule]
assert sum(F(x["utility_closedheavy"])-F(y["utility_closedheavy"]) for x,y in pairs("nominal"))/12==F(-5,144)
assert sum(F(x["first_delivered"])<F(y["first_delivered"]) for x,y in pairs("protected"))==5
assert all(x["first_min"]==y["first_min"] for x,y in pairs("protected"))
print("Closure-heavy mean loss under the low-current-priority nominal rule: 5/144 versus myopic.")
print("The protected policy held minimum coverage but cut useful first deliveries in five of twelve contexts.")
'''),
("funding",r'''
p=r/"funding_rl/northridge_inspector"
loc=list(csv.DictReader((p/"UNCERTAIN_LOCATORS.tsv").read_text().splitlines(),delimiter="\t"))
q=json.loads((p/"CHECK.json").read_text())
assert len(loc)==4 and {x["label_admitted"] for x in loc}=={"no"}
assert q["audit_locator"]=="H-16-95" and q["state_share_citation_page"]==69
assert q["pooled_closeout_citation_page"]==71 and q["signed_net_outcomes_admitted"]==0
assert {"GA-1033","GA-1042"}<=set(q["declaration_discovery"])
print("Archived audit receipt and scope ledger match: four descriptive rows, zero comparable funding labels.")
print("This cell checks typed archived evidence, not retrieval of the unavailable full audit or replay from original report bytes.")
'''),
("manuscript",r'''
appendix=(r/"manuscript_hydrology/timing_reserve_revision/APPENDIX.md").read_text()
need=("73/96 configurations","Twenty complete negative","ten gaps","immediate volume falls","H-16-95 page locators")
assert all(appendix.count(n)==1 for n in need)
assert appendix.count("@BASE@/research/")==5
print("Five Table V1 anchors trace to the checks with distinct claim boundaries.")
''')]
def cell(kind, ident, text):
    c=dict(cell_type=kind,id=ident,metadata={},source=text.strip().splitlines(keepends=True))
    if kind=="code":
        c.update(execution_count=None,outputs=[])
    return c
doc=dict(cells=[cell("markdown","scope",intro)]+[cell("code",ident,t) for ident,t in parts],
         metadata=dict(kernelspec=dict(display_name="Python 3",language="python",name="python3"),
                       language_info=dict(name="python",version="3.12")),
         nbformat=4,nbformat_minor=5)
Path("Appendix_V.ipynb").write_text(json.dumps(doc,ensure_ascii=False,indent=1)+"\n")
