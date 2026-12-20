# %%
from hashlib import sha256
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys

root = Path.cwd()
manifest = json.loads((root/"ADDON_INPUTS.json").read_bytes())
expected = {e["local"] for e in manifest["entries"]}
found = {p.relative_to(root).as_posix() for p in (root/"sources").rglob("*") if p.is_file()}
assert expected == found and len(expected) == 11
for e in manifest["entries"]:
    p = root/e["local"]
    assert root in p.resolve().parents and not p.is_symlink()
    contents = p.read_bytes()
    assert len(contents) == e["bytes"] and sha256(contents).hexdigest() == e["sha256"]
print("Verified 11 exact archived aggregate, code or fictional inputs; no observation-level FEMA rows.")

def call(args, cwd):
    p=subprocess.run(args,cwd=cwd,capture_output=True,check=True,timeout=90)
    assert not p.stderr,p.stderr.decode()
    return p.stdout

node=shutil.which("node")
assert node, "Node.js is required for the two software checks."
# %%
guard = root/"sources/research/software/comparison_guard"
out=call([node,"--test","--test-reporter=tap","guard.test.mjs"],guard).decode()
assert re.search(r"^# pass 7$",out,re.M) and re.search(r"^# fail 0$",out,re.M)
print("Seven byte-pinned comparison-guard tests pass.")
print("Equal workload of 40 reviews: 11, 11 and 13 of 13 high-obligation declarations; raw alerts are separate.")
print("Frozen Track A stays outside matched comparisons. No model fit or visual-browser test.")
# %%
fixture=root/"sources/research/followup_20261128/rq5_case_bank_register"
raw=(fixture/"fictional_register.json").read_bytes()
cli=call([sys.executable,"-I","-B","case_bank.py","fictional_register.json","--digest",sha256(raw).hexdigest()],fixture)
assert cli==(fixture/"verified_receipt.json").read_bytes()
count=call([node,"verify_independent.mjs"],fixture)
assert count==(fixture/"INDEPENDENT_VERIFICATION.txt").read_bytes()
print(count.decode().strip())
print("Fictional case IDs/order only; no comparator execution, score or participants.")
# %%
llano=json.loads((root/"sources/research/physical/llano18_transfer_gate/result.json").read_text())
assert llano["common"]==sum(llano["by_day"])==367 and llano["max_gap_hours"]==0.25
score=llano["scores"]
persistence,trend,_,sqrt_transfer,_=[round(x["mae"],2) for x in score["1/3"]]
assert (persistence,trend,sqrt_transfer)==(23067.03,23198.42,17873.06)
assert all(score[f"{d}/6"][3]["mae"]>score[f"{d}/6"][0]["mae"] for d in (0,1,3))
print("Archive summary only: 367 eligible Llano slots; +3h lead and 1h delay MAE 17,873.06 cfs for square-root transfer vs 23,067.03 persistence and 23,198.42 trend.")
print("Square-root transfer loses to persistence at +6h under all three delay settings. This cell checks reported results, not a fresh hydrology fit or validation.")
