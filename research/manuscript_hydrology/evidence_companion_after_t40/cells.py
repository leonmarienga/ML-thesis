# %%
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

root = Path.cwd()
manifest_bytes = (root / "INPUTS.json").read_bytes()
if sha256(manifest_bytes).hexdigest() != "34b959751b44133e9639f70d5040c103f17a7fce4d5e3382175864270599840f":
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
print(f"{len(expected)} exact archived files from {manifest['source_commit'][:8]}.")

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
