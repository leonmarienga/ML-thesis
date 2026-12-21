"""Acceptance test for the exact 108-page review ZIP, without Jupyter."""
from hashlib import sha256
from pathlib import Path
import json
import platform
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

zip_path = Path(sys.argv[1]).resolve()
digest = "76acd2c509dd42b11d1e9090a21aad1c8cba5f6123769b369caa180a32d8c4b6"
assert sha256(zip_path.read_bytes()).hexdigest() == digest
prefixes = ("notebook/", "comparison_notebook/")
targets = {
    "legacy": "notebook/inputs/timed/results.json",
    "add_on": "comparison_notebook/sources/research/physical/llano18_transfer_gate/result.json",
}
commands = {
    "combined": ("--legacy", "../notebook"),
    "legacy": ("--legacy", "../notebook"),
    "add_on": (),
}
receipt = {"sha256": digest, "python": platform.python_version(),
           "node": subprocess.check_output(["node", "--version"], text=True).strip(), "checks": []}

def run(staged, kind):
    cwd = staged / "comparison_notebook"
    return subprocess.run(
        [sys.executable, "-I", "-S", "-B", "replay.py", "--check", *commands[kind]],
        cwd=cwd, capture_output=True, text=True, timeout=120)

with ZipFile(zip_path) as z, tempfile.TemporaryDirectory(prefix="thesis-alt-py.") as work:
    names = [n for n in z.namelist() if n.startswith(prefixes) and not n.endswith("/")]
    assert len(names) == len(set(names))
    for n in names:
        assert not Path(n).is_absolute() and ".." not in Path(n).parts
    receipt["staged_members"] = len(names)
    for kind, operation in [("combined", "original"), ("legacy", "changed"),
                            ("legacy", "missing"), ("add_on", "changed"), ("add_on", "missing")]:
        root = Path(work) / (kind + "-" + operation)
        for n in names:
            p = root / n
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(z.read(n))
        if operation != "original":
            p = root / targets[kind]
            assert p.exists()
            if operation == "changed":
                p.write_bytes(p.read_bytes() + b" ")
            else:
                p.unlink()
        r = run(root, kind)
        if operation == "original":
            assert r.returncode == 0, r.stderr
            assert "17 cell outputs" in r.stdout and "four code cells executed" in r.stdout
            summary = r.stdout.strip()
        else:
            assert r.returncode != 0 and "four code cells executed" not in r.stdout
            if kind == "legacy":
                expected = ("Input changed: inputs/timed/results.json" if operation == "changed"
                            else "Unexpected or missing input paths")
                assert 'File "scope-02"' in r.stderr and expected in r.stderr, r.stderr
            else:
                line = 18 if operation == "changed" else 13
                assert f'File "addon-1", line {line},' in r.stderr and "AssertionError" in r.stderr, r.stderr
            summary = re.sub(r"/[^ ':\"\n]*/thesis-alt-py\.[^ ':\"\n]*/", "", r.stderr.strip().splitlines()[-1])
        receipt["checks"].append({"scope": kind, "fixture": operation, "status": r.returncode, "result": summary})
assert sha256(zip_path.read_bytes()).hexdigest() == digest
print(json.dumps(receipt, indent=2, ensure_ascii=False))
