"""Build and execute a portable, network-free verification notebook."""
from pathlib import Path
import argparse
import sys
import os
import tempfile

import nbformat as nbf
from IPython.utils.capture import capture_output
from ipykernel.inprocess.manager import InProcessKernelManager
from traitlets.config import Config

args = argparse.ArgumentParser()
args.add_argument("--check", action="store_true", help="Compare with the saved notebook instead of writing it")
opts = args.parse_args()
root = Path(__file__).resolve().parent
titles = [
    "Verify exact inputs",
    "T32: paired catastrophic error when tail membership is unresolved",
    "T32: named warnings and reference clocks",
    "T33: distinct funding actions, dispatch accounts and receipt",
    "T33: sensor ranges, ambiguity and abstention",
    "T33: fictional restart ledger and archived test matrix",
]
cells = [nbf.v4.new_markdown_cell(
    "# Record Identity and Measurement Range: verification notebook\n\n"
    "Scoped companion to manuscript Tables T32 and T33. Recomputes selected contrasts from the nine "
    "bundled documentary transcriptions or fictional inputs. It does not retrain models, verify first "
    "public delivery times, repeat browser exports or crash tests, establish interim or final funding labels, "
    "or estimate relief effectiveness. Frozen Track A and FY2025 outcomes are not used. "
    "Start the notebook in the folder containing INPUTS.json and inputs/.")]
code = (root / "cells.py").read_text().split("# %%\n")[1:]
for i, (title, source) in enumerate(zip(titles,code,strict=True),1):
    cells.extend([nbf.v4.new_markdown_cell(f"## {i}. {title}"), nbf.v4.new_code_cell(source.strip())])
for i,c in enumerate(cells):
    c.id = f"review-{i:02}"
nb = nbf.v4.new_notebook(cells=cells, metadata={
    "kernelspec":{"name":"python3","language":"python","display_name":"Python 3"},
    "language_info":{"name":"python"}})
with tempfile.TemporaryDirectory(prefix="review-profile-") as profile:
    cwd = Path.cwd()
    os.environ["IPYTHONDIR"] = profile
    os.chdir(root)
    km = InProcessKernelManager(config=Config({
        "HistoryManager":{"enabled":False,"hist_file":":memory:"}}))
    km.start_kernel()
    try:
        for count,c in enumerate((c for c in nb.cells if c.cell_type=="code"),1):
            with capture_output() as capture:
                result = km.kernel.shell.run_cell(c.source,store_history=False)
            if not result.success:
                raise SystemExit(f"{c.id}: {result.error_before_exec or result.error_in_exec}")
            if capture.stderr or capture.outputs or not capture.stdout:
                raise RuntimeError(f"Unexpected display or stream in {c.id}")
            c.execution_count = count
            c.outputs = [nbf.v4.new_output("stream",name="stdout",text=capture.stdout)]
    finally:
        km.shutdown_kernel()
        os.chdir(cwd)
nb.metadata["verification_mode"] = "fresh Python process, in-process Jupyter kernel, no server"
nbf.validate(nb)
out = nbf.writes(nb)+"\n"
if opts.check:
    if (root/"Record_Range_Verification.ipynb").read_text() != out:
        sys.exit("Executed notebook does not match saved bytes")
else:
    (root/"Record_Range_Verification.ipynb").write_text(out)
for c in nb.cells:
    for stream in c.get("outputs",[]):
        if stream.output_type != "stream" or stream.name != "stdout":
            raise RuntimeError(f"Unexpected cell output in {c.id}")
        print(stream.text,end="")
