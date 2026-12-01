from hashlib import sha256
from pathlib import Path
import sys
import nbformat as nf
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell
ROOT=Path(__file__).resolve().parent
manifest=ROOT/"INPUT_SHA256SUMS"
fingerprint=sha256(manifest.read_bytes()).hexdigest()
n=new_notebook(metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}})
intro="""# Appendix M verification

These tests reproduce the listed authentic retrospective and fictional computations only. Desmond uses rain observed after the midnight anchor and is not an operational forecast. Synthetic episodes are not real rivers. The Salima receipt verifies typed documentary arithmetic, not independent trigger evidence, cash delivery or causal effect. No FY2025 labels or participant records are included.

The bundled CAMELS-GB v2 station file is an exact copy of Coxon et al. (2025), [NERC EDS EIDC](https://doi.org/10.5285/9a46d428-958f-4ac1-86eb-94eee70c0955), under the Open Government Licence. Contains data supplied by UK Centre for Ecology & Hydrology, British Geological Survey, Environment Agency, Natural Resources Wales and Scottish Environmental Protection Agency.
"""
n.cells.append(new_markdown_cell(intro,id="m-scope"))
n.cells.append(new_code_cell("""
import gzip, json, os, shutil, subprocess, sys, tempfile
from hashlib import sha256
from pathlib import Path, PurePosixPath
root = Path(os.environ.get("ML_THESIS_EVIDENCE", "evidence")).resolve()
m = root.parent / "INPUT_SHA256SUMS"
assert sha256(m.read_bytes()).hexdigest() == MANIFEST_HASH
manifest = {}
for row in m.read_text().splitlines():
    dig, name = row.split("  ",1)
    p = PurePosixPath(name)
    assert not p.is_absolute() and ".." not in p.parts and p not in manifest
    manifest[p] = dig
actual = {p.relative_to(root) for p in root.rglob("*") if p.is_file()}
assert set(manifest) == actual and len(actual) == 30
for p, dig in manifest.items():
    assert sha256((root/p).read_bytes()).hexdigest() == dig, str(p)
def run(folder, *args):
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", OPENBLAS_NUM_THREADS="1")
    r = subprocess.run([sys.executable,"-B",*args],cwd=folder,env=env,capture_output=True,check=True)
    assert not r.stderr
    return r.stdout
def stage(tmp, sub):
    p = Path(tmp)/sub
    shutil.copytree(root/sub,p)
    return p
print("Verified 30 exact inputs including the licensed station object.")
""".strip().replace("MANIFEST_HASH",repr(fingerprint)),id="m-check-inputs"))
n.cells.append(new_code_cell("""
with tempfile.TemporaryDirectory() as tmp:
    p=stage(tmp,"desmond")
    fit=p/"fit.new.json"
    run(p,"run.py","fit","station.csv","--fit",fit.name)
    assert fit.read_bytes()==(p/"fit.json").read_bytes()
    scores=run(p,"run.py","score","station.csv","--fit",fit.name)
    assert scores==gzip.decompress((p/"scores.csv.gz").read_bytes())
    (p/"scores.csv").write_bytes(scores)
    assert run(p,"verify.py","station.csv")== (p/"summary.json").read_bytes()
    s=json.loads((p/"summary.json").read_bytes())
    assert s["daily_method_rows"]==1080
    a=s["metrics_mm_h_excluding_peak_hour"]["desmond"]
    print(f"Desmond trajectory MAE (mm/h): dry {a['recession']['mae']:.5f}, CEH-GEAR {a['cehgear']['mae']:.5f}, GRaD-GB {a['gradgb']['mae']:.5f}.")
    print("1,080 rows reproduced, with post-anchor observed rain and daily midnight resets.")
""".strip(),id="m-desmond"))
n.cells.append(new_code_cell("""
with tempfile.TemporaryDirectory() as tmp:
    t=stage(tmp,"transfer")
    raw=run(t,"experiment.py")
    (t/"ledger.csv").write_bytes(raw)
    assert sha256(raw).hexdigest()=="46d4bceb4ac9f68615caa3d77f5ae350538739924b6a37ce0a98bb7ea43fe5e4"
    assert run(t,"summarize.py")== (t/"summary.json").read_bytes()
    assert run(t,"verify.py").startswith(b"12,288 metrics rows")
    p=stage(tmp,"constraint")
    prior=(p/"repeats.csv").read_bytes()
    run(p,"run.py")
    assert prior==(p/"repeats.csv").read_bytes()
    assert run(p,"verify.py")== (p/"summary.json").read_bytes()
    print("12,288 fictional transfer rows and 400 constrained repeat summaries reproduced.")
    print("Neither reproducibility result demonstrates transfer to actual catchments.")
""".strip(),id="m-fictional"))
n.cells.append(new_code_cell("""
out=run(root/"salima","audit.py")
assert out==(root/"salima"/"receipt.json").read_bytes()
a=json.loads(out)
assert not a["raw_trigger_replayed"] and a["cash_achieved_later_update"]==0
print("Verified the Salima documentary arithmetic; 1,000 targeted households, zero cash reached per the later report.")
print("No trigger replay, field effectiveness or participant experiment was run.")
""".strip(),id="m-salima"))
out=Path(sys.argv[1])
if out.exists():
    raise FileExistsError(out)
nf.validate(n)
nf.write(n,out)
