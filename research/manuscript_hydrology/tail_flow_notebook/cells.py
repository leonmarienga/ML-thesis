# %%
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path.cwd()
manifest_bytes = (root / "INPUTS.json").read_bytes()
if sha256(manifest_bytes).hexdigest() != "6f58a397b4f5d49fe6af26dcea492e25fde73e718b1d940c56dbdd0c57ae315f":
    raise ValueError("Input manifest digest mismatch")
manifest = json.loads(manifest_bytes)
expected = {item["local"] for item in manifest["entries"]}
found = {p.relative_to(root).as_posix() for p in (root/"inputs").rglob("*") if p.is_file()}
if found != expected:
    raise ValueError("Unexpected or missing input paths")
for item in manifest["entries"]:
    p = root / item["local"]
    if p.is_symlink() or root not in p.resolve().parents:
        raise ValueError("Input outside replay root")
    data = p.read_bytes()
    if len(data) != item["bytes"] or sha256(data).hexdigest() != item["sha256"]:
        raise ValueError("Input changed: " + item["local"])
print(f"{len(expected)} exact archived files, pinned to {len({item.get('commit',manifest['source_commit']) for item in manifest['entries']})} commits.")

def matched_execution(folder, script, argument, expected_output):
    directory = root / "inputs" / folder
    p = subprocess.run([sys.executable,"-I","-B",script,argument],cwd=directory,capture_output=True,check=True)
    if p.stderr or p.stdout != (directory / expected_output).read_bytes():
        raise ValueError("Replay differs from archived " + folder + " output")
    return p.stdout.decode()

# %%
coastal = json.loads(matched_execution("coastal","reconcile.py",".","RESULTS.json"))
iden = coastal["idalia"]
matthew = coastal["matthew"]
print(f"Charleston: {sum(v['exact_unflagged'] for v in coastal.values())} exact common hourly heights.")
print(f"Idalia reported peak: {iden['six_peak']['height_m']} m (six-minute), {iden['hour_peak']['height_m']} m (hourly); MHHW.")
print(f"Matthew: peak comparison withheld; {len(matthew['six_flags'])} inferred six-minute rows.")

# %%
frame = json.loads(matched_execution("frame","analyze.py",".","RESULTS.json"))
matched_execution("frame","verify.py",".","VERIFY.txt")
assert frame["strict_source_agreement"] is False
print(f"Roster: {frame['rows_openfema']} OpenFEMA area rows, {frame['distinct_openfema']} declarations, {frame['distinct_mirror']} mirror matches.")
print(f"{len(frame['case_interval_triage_pairs'])} cross-window date overlaps; one documented Bavi pair retained, not rechecked here.")
print("Zero cases admitted; funding outcomes and decision clocks not assessed.")

# %%
from fractions import Fraction
sim = json.loads((root/"inputs/runoff/RESULTS.json").read_bytes())
subset = [r for r in sim["cases"].values() if r["grid"]=="fine" and r["probe"]]
assert len(subset)==12
for d in (5,15,30):
    cases = [(c["reference"],c["cadence"][str(d)]["point_peaks"]) for c in subset]
    assert all(len(p)==d and max(p)<=ref for ref,p in cases)
    loss=max(ref-min(p) for ref,p in cases)
    misses=sum(sum(x<500000 for x in p) for ref,p in cases if ref>=500000)
    positive=sum(ref>=500000 for ref,p in cases)
    ref=next(x for x in sim["summary"] if x["grid"]=="fine" and x["cadence"]==d)
    assert [loss,misses]==[ref["max_point_loss"],ref["point_below_50"]]
    print(f"{d} min: peak loss at most {loss/sim['scale']:.4f} L/s; {misses}/{positive*d} illustrative threshold misses among positive-reference case-phases.")
print("Aggregation of archived simulation peaks, not a new SWMM run or a field validation.")

# %%
dispatch = json.loads(matched_execution("dispatch","reconcile.py","CAPTURE.json","RESULTS.json"))
assert len(dispatch)==6
for arm in ("unaided","assisted","automated"):
    scores={Fraction(a["weighted_service"]) for a in dispatch if a["arm"]==arm}
    assert len(scores)==1 and all(Fraction(a["minimum"])==0 for a in dispatch if a["arm"]==arm)
    print(f"{arm}: weighted service {scores.pop()}, minimum 0.")
print("Exact fictional score replay from previously captured browser receipts; no browser rerun or human study.")

# %%
def replay_new(folder, disposition):
    directory = root / "inputs" / folder
    p = subprocess.run([sys.executable, "-I", "-B", "replay.py"], cwd=directory,
                       capture_output=True, check=True, timeout=90)
    archived = (directory / "results.json").read_bytes()
    if p.stderr or p.stdout != archived:
        raise ValueError("Exact output differed: " + folder)
    print(disposition)
    return json.loads(p.stdout)

t = replay_new("timed", "Fictional queue: 240 paired cells, four rules per cell, no participants.")
a,b=t["budget_results"]["8"],t["budget_results"]["10"]
assert t["rows"]==240
assert a["wait1"]["vs_human"]==[36,12,0] and b["wait1"]["vs_human"]==[0,6,42]
assert [b[k]["finals"] for k in ("wait1","wait4")]==[144,108]
print("Short wait vs unaided: 36 losses at budget 8; 42 wins at budget 10. At budget 10 longer wait records 108 timely finals versus 144.")

# %%
p = replay_new("paired", "Same-demand comparison: fictional demands unaffected by the allocation.")
assert (p["cells"],p["state_pair_checks"],p["additional_strict_directions"])==(7840,70560,686)
print("686 strict directions become identifiable using a common demand vector rather than separate score ranges.")

# %%
h = replay_new("offset", "Synthetic relative elevation error; no physical calibration.")
assert h["tail_comparisons"]==4374 and h["zero_clearance_tail_units"][-1]==[243,1]
print("At zero nominal clearance, the probability all six cells flood is 1/3 with shared error versus 1/729 with independent error.")

# %%
v = replay_new("vermont", "Recomputed from a pinned USGS table transcription; no download or independent event validation.")
assert (v["pair_order_changes"],v["sites"],v["gages"])==(9,103,45)
print("Nine of 15 pairs reorder after drainage-area normalization. The matched sites span two events; sites are not independent events.")

# %%
fold = (root/"inputs/fold/REPORT.md").read_text()
assert all(s in fold for s in ("204 prediction rows","17 prediction variants","12 rows","leaving 148"))
print("Recorded evidence only: separately tested 204 prediction rows across 17 variants after changing fictional held targets.")
print("This cell verifies the pinned report, not the outcome of model execution; the clean fold requires the separate wheel lock and two frozen source modules.")
# %%
import csv
with (root/"inputs/tailarchive/RESULTS.csv").open() as handle:
    upper = [r for r in csv.DictReader(handle) if r["years"] == "pooled"]
assert len(upper)==4
assert sorted(int(r["covered"]) for r in upper)[::3]==[279,283]
assert all((r["n"],r["tails"],r["tails_covered"])==("308","9","0") for r in upper)
with (root/"inputs/tailarchive/QUEUES.csv").open() as handle:
    queues = [r for r in csv.DictReader(handle) if r["slots"]=="40"]
assert len(queues)==6 and all(int(r["hits"])=={200:4,500:3}[int(r["threshold_musd"])] for r in queues)
swap={int(r["threshold_musd"]):int(r["slots"])-int(r["overlap_real"]) for r in queues if r["arm"]=="swap"}
assert swap=={200:7,500:6}
print("Archived summaries only: 279–283 of 308 covered, 0/9 at or above $50M in all four upper-limit arms.")
print("At fixed workload 40 all three screening arms catch 4/4 at $200M+ and 3/3 at $500M+, despite 7 and 6 list replacements under swaps.")
print("No model or interval refit; the cohorts are already examined, not independent confirmation.")

# %%
import shutil
import tempfile

def scratch_replay(folder, scripts, payload, comparisons, argument=()):
    src=root/"inputs"/folder
    with tempfile.TemporaryDirectory(prefix="pinned-evidence-run-") as tmp:
        work=Path(tmp)
        for name in [*scripts,*payload]:
            shutil.copyfile(src/name,work/name)
        streams=[]
        for script in scripts:
            p=subprocess.run([sys.executable,"-I","-B",script,*argument],cwd=work,
                             capture_output=True,check=True,timeout=60)
            assert not p.stderr
            streams.append(p.stdout)
        for name in comparisons:
            assert (work/name).read_bytes()==(src/name).read_bytes(),name
        ledger=work/"PREDICTIONS.csv"
        return streams,sha256(ledger.read_bytes()).hexdigest() if ledger.is_file() else None

streams,_=scratch_replay("taildesign",("build.py","verify.py"),(),("DESIGN.csv","FINITE_RANK.csv"))
assert b"12 exact-test design rows" in streams[1]
print("Reproduced all 12 exact designs and 4 calibration rank rows; planning only, not observed model performance.")

# %%
streams,digest=scratch_replay("washita",("build.py","verify.py"),("series.txt","INPUT.sha256"),("RESULTS.csv",),("series.txt",))
record=(root/"inputs/washita/VALIDATION.txt").read_bytes()
assert record.startswith(streams[1]) and digest.encode() in record and b"2260 PREDICTIONS.csv" in record
print("Reconstructed 2,259 matched forecast-time slots and 45 summaries from pinned USGS transcriptions.")
print("One examined flood, emulated delays, no forecast issuance or independent physical validation.")
