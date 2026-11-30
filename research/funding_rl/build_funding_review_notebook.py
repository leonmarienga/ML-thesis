"""Optional Jupyter front end to an offline fixed-ledger verification, not a training notebook."""
import argparse
import os
from pathlib import Path

import nbformat
from ipykernel.inprocess.manager import InProcessKernelManager
from IPython.utils.capture import capture_output
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook, new_output

CELLS = [
("scope", "m", """# Funding research edition: offline verification
Use the committed, pre-FY2025 artifacts in the ML-thesis checkout. This adds the funding checks for Table T19 and Appendix I; the fixed supervisor-review notebook and its scope are unchanged. This verifies evidence arithmetic and the manuscript rebuild, not a new experimental cohort, model fitting, a live application, or university submission."""),
("root", "c", """from pathlib import Path
import json
import os
import sys
from subprocess import run

root = Path(os.environ.get("ML_THESIS_REPO", ".")).resolve()
funding = root / "research/funding_rl"
assert (funding / "verify_funding_edition.py").is_file(), "Set ML_THESIS_REPO to the project checkout."
result = json.loads(run([sys.executable, "-I", "-S", str(funding / "verify_funding_edition.py"),
                         str(root)], text=True, capture_output=True, check=True).stdout)
print(result["scope"])"""),
("source", "c", """assert (result["chapters"], result["appendices"], result["relative_dependencies"]) == (6, 9, 33)
assert result["t19_claim_fragments_verified"] == 16 and result["artifact_hashes_verified"] == 56
print("Source rebuilt; six chapters, nine appendices, 33 dependencies and 16 Table T19 claim fragments verified.")"""),
("amount", "c", """checks = result["study_recomputations"]
assert result["original_prediction_rows"] == 1880
assert checks["band_count"]["prediction_rows"] == 4888
assert checks["static"]["rows"] == 12032
print("Original, matched band-count and static-controller prediction summaries reconciled.")"""),
("screening", "c", """assert checks["screen"]["verified_year_arm_quota_cells"] == 54
assert checks["screen"]["verified_aggregate_arm_quota_cells"] == 9
print("Same annual review workload verified for each catastrophic screening arm.")"""),
("controller", "c", """assert checks["reward_action"]["verified_case_arm_rows"] == 16168
assert checks["physical"]["verified_case_arm_rows"] == 9024
assert checks["physical"]["upper_direct_amount_parity"]
print("Reward/action and physical feature comparisons reconciled; no deployment implication.")"""),
("receipt", "c", """print(json.dumps(result, indent=2, sort_keys=True))"""),
]


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo",type=Path)
    p.add_argument("out",type=Path)
    x=p.parse_args()
    os.environ["ML_THESIS_REPO"]=str(x.repo.resolve())
    nb=new_notebook(cells=[(new_markdown_cell if kind=="m" else new_code_cell)(s,id=tag)
                           for tag,kind,s in CELLS],
                    metadata={"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},
                              "language_info":{"name":"python"}})
    nbformat.validate(nb)
    # This supported Jupyter kernel mode uses no loopback sockets.
    manager=InProcessKernelManager()
    manager.start_kernel()
    try:
        for count, cell in enumerate((c for c in nb.cells if c.cell_type=="code"),1):
            with capture_output() as captured:
                run=manager.kernel.shell.run_cell(cell.source,store_history=True)
            if not run.success or captured.outputs:
                raise ValueError(f"Unexpected result in cell {cell.id}: {captured.stdout} {captured.stderr}")
            cell.execution_count=count
            for name in ("stdout","stderr"):
                t=getattr(captured,name)
                if t:
                    cell.outputs.append(new_output("stream",name=name,text=t))
    finally:
        manager.shutdown_kernel()
    nb.metadata["verification_mode"]="ipykernel in-process; no socket or browser execution"
    nbformat.validate(nb)
    if any(c.execution_count is None or any(o.output_type=="error" for o in c.outputs)
           for c in nb.cells if c.cell_type=="code"):
        raise ValueError("Notebook execution incomplete")
    nbformat.write(nb,x.out)


if __name__=="__main__":
    main()
