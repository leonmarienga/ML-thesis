"""Deterministically create the unexecuted Appendix U notebook."""
from pathlib import Path
import json

markup="""# Appendix U: joint disruption, evidence admission and software checks
Run from this folder with the exact local `stage` roster. This notebook verifies scoped evidence and fictional fixtures, not model retraining, real-time source availability, human effects, public routing advice or deployment. No funding microdata, embargoed outcomes, or participant data are read."""
parts=[
("manifest", r'''
from pathlib import Path
from fractions import Fraction
import csv, hashlib, json, subprocess, sys, tempfile
from collections import Counter
from shutil import copyfile
root = Path("stage").resolve()
pins = dict((p,h) for h,p in (x.split("\t") for x in Path("MANIFEST.tsv").read_text().splitlines()))
assert len(pins)==21
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
assert actual==pins.keys()
for p,h in pins.items():
    assert hashlib.sha256((root/p).read_bytes()).hexdigest()==h, p
def records(p):
    return list(csv.DictReader(p.read_text().splitlines()))
def exercise(folder, script, *args):
    return subprocess.check_output([sys.executable,"-B","-I","-S",script,*args],cwd=folder)
print("Verified 21 exact, local evidence and code inputs.")
'''),
("funding", r'''
fund=root/"research/funding_rl"
r=records(fund/"cyclone_1992_funding/EVIDENCE.csv")
assert (len(r),len({x["episode"] for x in r}))==(4,3)
sums = [int(x["dod_est_cost_1000usd"])+int(x["corps_est_cost_1000usd"]) for x in r]
assert sums==[int(x["sum_est_cost_1000usd"]) for x in r] and sum(sums)==558894
assert {x["eligible_signed_target"] for x in r}=={"no"}
print("4 declarations, 3 episodes, $558.894M scoped cost estimate, zero eligible signed targets.")
p=fund/"episode_admission"
assert exercise(p,"screen.py","CASES.json")== (p/"RESULTS.json").read_bytes()
report=exercise(p,"verify.py")
assert report==(p/"CHECK.txt").read_bytes()
print(report.decode().strip())
'''),
("coverage", r'''
source=root/"research/followup_20261128"
r=records(source/"ahero_warning_week_census/RESULTS.csv")
same=[x for x in r if x["radius_m"]=="1250"]
assert len(r)==24 and len(same)==6 and len({x["group"] for x in same})==3
assert Counter(x["point"] for x in same)=={"nodata":5,"excluded":1}
no_valid=[x for x in same if int(x["valid_zero"])+int(x["valid_flood"])==0]
assert len(no_valid)==5 and all(int(x["nodata"])==12389 for x in no_valid)
hit=next(x for x in same if x["point"]=="excluded")
assert int(hit["valid_zero"])+int(hit["valid_flood"])==7012 and int(hit["valid_flood"])==408
print("Ahero archive: six slices, three passes; five no-data buffers; bridge excluded in the sixth (408 nearby detected pixels).")
'''),
("helene", r'''
p=source/"helene_joint_route"
out=exercise(p,"replay.py")
assert out==(p/"CHECK.txt").read_bytes()
lines=out.decode().splitlines()
assert sum("paired reported closures" in s for s in lines)==3
assert any(s=="11 ft: not_ruled_out_by_width_alone -> over_stated_limit" for s in lines)
print("Three paired report dates; the 11-ft example changes status under the stated 12-to-10-ft width limit.")
print("These indexed records do not verify any end-to-end trip or first receipt.")
'''),
("detour", r'''
p=root/"research/synthetic/shared_bridge_redundancy"
assert exercise(p,"experiment.py")== (p/"RESULTS.csv").read_bytes()
assert exercise(p,"verify.py")== (p/"CHECK.txt").read_bytes()
r=[x for x in records(p/"RESULTS.csv") if
   [x["bridge"],x["high_feeder"],x["low_feeder"],x["detour"]]==["9/10","9/10","9/10","3/4"]]
v={(x["plan"],x["dependence"]):Fraction(x["p_zero"]) for x in r}
assert (v["bridge","independent"],v["detour","independent"],
        v["detour","weak_when_bridge_closed"])==(Fraction(109,1000),Fraction(19,400),Fraction(23,200))
print("216 exact rows regenerated and independently checked.")
print("Fictional neither-served probabilities: 10.90% shared, 4.75% independent detour, 11.50% closure-sensitive detour.")
'''),
("tabletop", r'''
p=source/"rq5_app_boundary"
with tempfile.TemporaryDirectory() as td:
    td=Path(td)
    for f in (p/"app.py",p/"verify.py",source/"rq5_advice_boundary/gateway.py",source/"rq5_common_score/score_dispatch.py"):
        copyfile(f,td/f.name)
    out=subprocess.check_output([sys.executable,"-B","-I","-S","-c",
        'import sys,runpy;sys.path.insert(0,".");runpy.run_path("verify.py")'],cwd=td)
assert out==(p/"CHECK.txt").read_bytes()
print(out.decode().strip())
print("The fixture verifies no human effect, live authentication, or multi-worker transactions.")
'''),
("manuscript", r'''
appendix=(root/"research/manuscript_hydrology/route_study_revision/APPENDIX.md").read_text()
anchors=("zero comparable signed labels","Six fixtures and twelve link realizations",
         "sixth excludes the exact bridge sample","12 to 10 ft",
         "10.90% shared versus 4.75% independent detour or 11.50%",
         "one final accepted across sixteen concurrent fixture requests")
assert all(appendix.count(a)==1 for a in anchors)
assert appendix.count("@BASE@/research/")==6
print("Six Table U1 rows trace to the local checks and have separate claim boundaries.")
''')]
def cell(k,s,name):
    d={"cell_type":k,"id":name,"metadata":{},"source":s.strip().splitlines(keepends=True)}
    if k=="code":
        d.update(execution_count=None,outputs=[])
    return d
nb={"cells":[cell("markdown",markup,"read-first")]+[cell("code",s,k) for k,s in parts],
    "metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},
    "nbformat":4,"nbformat_minor":5}
Path("Appendix_U.ipynb").write_text(json.dumps(nb,ensure_ascii=False,indent=1)+"\n")
