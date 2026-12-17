"""Create a deterministic notebook and execute it in a fresh in-process kernel."""
import argparse
import os
from pathlib import Path
import tempfile
import nbformat as nbf
from IPython.utils.capture import capture_output
from ipykernel.inprocess.manager import InProcessKernelManager
from traitlets.config import Config

args = argparse.ArgumentParser()
args.add_argument("--check",action="store_true")
check = args.parse_args().check
root = Path(__file__).resolve().parent
titles = ("Verify pinned inputs", "Charleston: hourly versus six-minute archive",
          "FY2027: label-free discovery roster", "Synthetic runoff: reporting interval",
          "Offline prototype: dispatch score reconciliation",
          "Fictional decisions under a shared deadline", "Paired uncertain demand",
          "Shared elevation error", "Vermont documentary support",
          "Recorded fictional training rehearsal (not rerun)",
          "Catastrophic screening and upper-limit archives",
          "Rare-band validation design", "Archived Washita increment transfer")
cells = [nbf.v4.new_markdown_cell(
    "# Offline evidence companion\n\n"
    "A post-Appendix-W companion to selected thesis results. Open the notebook from the directory containing INPUTS.json and inputs/. "
    "It reruns the Charleston and FY2027 data checks, summarizes fixed synthetic SWMM outputs, and independently scores archived fictional browser captures. "
    "It also reruns four compact fixtures, locates the fictional training check, audits tail summaries, and replays two additional computations. It does not run the browser or SWMM anew, revalidate government notice bytes, retrieve outcomes, retrain any funding model, or assess real participants.")]
for i,(title,code) in enumerate(zip(titles,(root/"cells.py").read_text().split("# %%\n")[1:],strict=True),1):
    cells += [nbf.v4.new_markdown_cell(f"## {i}. {title}"),nbf.v4.new_code_cell(code.strip())]
for i,c in enumerate(cells):
    c.id=f"scope-{i:02}"
nb=nbf.v4.new_notebook(cells=cells,metadata={
    "kernelspec":{"name":"python3","language":"python","display_name":"Python 3"},
    "language_info":{"name":"python"},
    "verification_mode":"fresh Python process, in-process Jupyter kernel, no server"})
with tempfile.TemporaryDirectory(prefix="evidence-profile-") as config:
    os.environ["IPYTHONDIR"]=config
    cwd=Path.cwd()
    os.chdir(root)
    km=InProcessKernelManager(config=Config({"HistoryManager":{"enabled":False,"hist_file":":memory:"}}))
    km.start_kernel()
    try:
        for i,c in enumerate((c for c in cells if c.cell_type=="code"),1):
            with capture_output() as captured:
                outcome=km.kernel.shell.run_cell(c.source,store_history=False)
            if not outcome.success:
                raise SystemExit(f"{c.id}: {outcome.error_before_exec or outcome.error_in_exec}")
            if captured.stderr or captured.outputs or not captured.stdout:
                raise RuntimeError(f"Unexpected stream {c.id}")
            c.execution_count=i
            c.outputs=[nbf.v4.new_output("stream",name="stdout",text=captured.stdout)]
    finally:
        km.shutdown_kernel()
        os.chdir(cwd)
nbf.validate(nb)
data=nbf.writes(nb)+"\n"
p=root/"Evidence_Companion.executed.ipynb"
if check:
    if p.read_text()!=data:
        raise SystemExit("Executed notebook differs from archived bytes")
else:
    p.write_text(data)
for c in cells:
    for stream in c.get("outputs",[]):
        print(stream.text,end="")
