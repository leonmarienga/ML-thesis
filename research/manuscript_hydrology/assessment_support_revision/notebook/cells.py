# %% Exact inputs and evidence boundaries
from csv import DictReader
from datetime import date
from fractions import Fraction as F
from hashlib import sha1, sha256
from itertools import product
from json import loads
from pathlib import Path

manifest = Path("INPUTS.tsv").read_bytes()
assert sha256(manifest).hexdigest() == "4be448536cc2924ef1b312d84c41661faf332cf6b9db4d353f6619e428bb6292", "Manifest changed"
pinned = list(DictReader(manifest.decode().splitlines(), delimiter="\t"))
root = Path("evidence")
allowed = {r["name"] for r in pinned}
assert len(pinned) == len(allowed) == 8
assert all(p.is_file() and not p.is_symlink() for p in root.iterdir())
assert {p.name for p in root.iterdir()} == allowed, "Unregistered or missing evidence file"
inputs = {p.name: p.read_bytes() for p in root.iterdir()}
for r in pinned:
    payload = inputs[r["name"]]
    assert sha256(payload).hexdigest() == r["sha256"], r["name"]
    assert sha1(f"blob {len(payload)}\0".encode()+payload).hexdigest() == r["blob"],r["name"]

def rows(file):
    return list(DictReader(inputs[file].decode().splitlines()))

print("Eight pinned inputs verified; no training datasets or reserved outcomes loaded.")

# %% T30: documentary timing and strict admission
ian = rows("IAN.csv")
assert len(ian)==12
by_key = {(r["cutoff_utc"],r["selection_clock"]):r for r in ian}
for t,field,nominal,proxy in (
    ("2022-10-06T13:00:00+00:00","region_viii_imat_city","Kissimmee","Miami"),
    ("2022-10-07T12:45:00+00:00","fed_sar_coordination_status","reported_demobilized","operational_in_Orlando"),
):
    assert by_key[t,"nominal_title"][field]==nominal
    assert by_key[t,"subscriber_proxy"][field]==proxy
h = rows("HELENE.csv")
assert [int(r["open"])+int(r["closed"]) for r in h]==[28,34,34]
days=[(date.fromisoformat(r["status_date"])-date(2024,9,28)).days for r in h]
assert [sum(d<=k for d in days) for k in (1,7,30)]==[0,0,3]
assert all(r["matched_pre_cutoff_public_receipt"]=="unknown" and r["stable_mission_ids"]=="absent" for r in h)
print("T30: two Ian status contrasts; Helene calendar 0/0/3 versus strict 0/0/0 editions. No signed outcomes.")

# %% T31: authentic reach estimates and fictional flood warnings
q=[(int(r["peak_2016_cfs"]),int(r["peak_2018_cfs"])) for r in rows("REACHES.csv")]
assert len(q)==3 and all(0<a<b for a,b in q)
raw=sum(F(b-a,3) for a,b in q)
scaled=sum((b-F(656,660)*a)/3 for a,b in q)
assert raw==1230 and scaled==F(617020,495)
f=rows("FLOOD.csv")
assert len(f)==18
for law in ("opposed","independent","coincident"):
    def brier(arm):
        return sum(F(r[law])*(1-F(r[arm]))**2 + (1-F(r[law]))*F(r[arm])**2 for r in f)/18
    assert brier("union")<min(brier("elevation"),brier("closed"))
assert all((F(r["union"])>=F(1,2))==(F(r["closed"])>=F(1,2)) for r in f)
print(f"T31: Ellicott scaling {float(scaled):.3f} vs {float(raw):.3f} cfs; lower fictional Brier in all three laws but unchanged 0.5 alerts.")

# %% T31: service aggregation
a=rows("ALLOC.csv")
assert len(a)==80
demand=(3,5,4,4)
vectors=[tuple(int(r[f"s{i}"]) for i in range(1,5)) for r in a]
assert len(set(vectors))==80 and all(sum(x)==8 for x in vectors)
site=lambda x:min(F(y,z) for y,z in zip(x,demand))
for group in ((0,1),(0,2),(0,3)):
    other=tuple(i for i in range(4) if i not in group)
    def metric(x):
        return min(F(sum(x[i] for i in g),sum(demand[i] for i in g)) for g in (group,other))
    best=max(map(metric,vectors))
    tied=[x for x in vectors if metric(x)==best]
    assert len(tied)==20 and sum(0 in x for x in tied)==11
    assert metric((2,2,2,2))==best
assert [x for x in vectors if site(x)>=F(2,5)]==[(2,2,2,2)]
print("T31: 11 of 20 tied optima leave a site unserved for each partition; 40% site floor keeps all three optima.")

# %% T31: replay expected least-site service from exported plans
fixture,export=(loads(inputs[k]) for k in ("EXPORT_FIXTURE.json","EXPORT.json"))
assert sha256(inputs["EXPORT.json"]).hexdigest()==fixture["example"]["sha256"]
assert fixture["study_commit"]==export["studyCommit"] and export["fictional"]
ds=[z["demand"] for z in fixture["zones"]]
states=[(0,0),(1,0),(0,1),(1,1)]
assert sum(export["scenarioWeights"])==export["denominator"]
least=[]
for rec in export["policies"]:
    u,v,x,y=rec["plan"]
    assert (u+v)*fixture["stock_cost"]["protected"]+(x+y)*fixture["stock_cost"]["contingent"]<=fixture["shared_stock"]
    e=sum(F(w,export["denominator"])*min(F(u+i*x,ds[0]),F(v+j*y,ds[1]))
          for w,(i,j) in zip(export["scenarioWeights"],states))
    assert abs(float(100*e)-rec["metricsPercent"]["min"])<1e-10
    least.append(float(100*e))
assert least==[22.0,24.4]
print("T31: two exact export service scores replayed (22.0%, 24.4%) with a separate demand manifest.")

# %% T31: assignment contrasts and missing hybrid finals
ad=rows("ADVICE.csv")
assert len(ad)==6
known=[r for r in ad if r["hybrid"]]
assert len(known)==4
for target,observed,lower,upper in (("human_only",F(15,4),F(-50,3),F(50,3)),("ai_only",F(0),F(-127,6),F(73,6))):
    assert F(sum(int(r["hybrid"])-int(r[target]) for r in known),4)==observed
    v=sum(int(r["hybrid"]) for r in known)-sum(int(r[target]) for r in ad)
    assert (F(v,6),F(v+200,6))==(lower,upper)
assert (100+1)**2==10201
print("T31: completed contrasts +3.75 and 0; all-assigned bounds [-50/3,50/3] and [-127/6,73/6].")

# %% What was not checked
print("Selected evidence replay only. Not live data acquisition, original forecast skill, field effects, human evaluation, or model retraining.")
