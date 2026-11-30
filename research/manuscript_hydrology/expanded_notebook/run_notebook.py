"""Execute offline using a fresh process with an in-process Jupyter kernel."""
import argparse
import os
from pathlib import Path
import tempfile

from IPython.utils.capture import capture_output
from ipykernel.inprocess.manager import InProcessKernelManager
import nbformat
from nbformat.v4 import new_output
from traitlets.config import Config


def execute(source, evidence, out):
    nb = nbformat.read(source, as_version=4)
    with tempfile.TemporaryDirectory(prefix="thesis kernel ") as folder:
        cwd = Path.cwd()
        os.environ.update({"HOME": folder, "IPYTHONDIR": folder,
                           "ML_THESIS_EVIDENCE": str(evidence.resolve(strict=True))})
        os.chdir(folder)
        config = Config({"HistoryManager": {"hist_file": ":memory:", "enabled": False}})
        manager = InProcessKernelManager(config=config)
        manager.start_kernel()
        try:
            for count, cell in enumerate((c for c in nb.cells if c.cell_type == "code"), 1):
                with capture_output() as capture:
                    result = manager.kernel.shell.run_cell(cell.source, store_history=False)
                if not result.success:
                    raise ValueError(f"Execution failed in {cell.id}: {result.error_before_exec or result.error_in_exec}")
                if capture.stderr or capture.outputs or not capture.stdout:
                    raise ValueError(f"Unexpected display or stream in {cell.id}")
                cell.execution_count = count
                cell.outputs = [new_output("stream", name="stdout", text=capture.stdout)]
        finally:
            manager.shutdown_kernel()
            os.chdir(cwd)
    nb.metadata["verification_mode"] = "fresh Python process; in-process ipykernel; no Jupyter server"
    nbformat.validate(nb)
    nbformat.write(nb, out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.resolve() == args.source.resolve() or args.output.exists():
        raise ValueError("Use a new output file")
    execute(args.source, args.evidence, args.output)


if __name__ == "__main__":
    main()
