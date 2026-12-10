# Executed T29 notebook: evidence units and validation

The notebook checks the six post-seal evidence rows integrated into [Table T29](../REPORT.md). It rechecks the derived Rhodes acquisition/delivery timing against the archived exact records, 150 published PAGER intensity bins, arithmetic and rejected band substitutions in the GAO extract, 945 allocation law/placement scores using archived recourse, 600 exact runoff endpoints and decisions, and 38 simulated human–AI study design cells. It does not fetch documentary sources, fit simulation solvers or historical models, or establish release receipt, real policy effects, participant findings or comparable signed obligations.

## Reproduce

Use the nine files and exact SHA-256 and Git object identities listed in [INPUTS.tsv](INPUTS.tsv), all at commit `9cb3d970fd02f291259748759b8b842389492b6e`. In a clean directory, place the unchanged INPUTS.tsv and a subdirectory called `evidence/` containing only the nine files named in its first column. Then from this notebook's source directory:

```sh
bash replay.sh /path/to/clean-directory
python -I -B build.py /path/to/fresh-T29.ipynb
python -m venv /path/to/new-venv
/path/to/new-venv/bin/python -m pip install -r requirements-execution.txt
/path/to/new-venv/bin/python -I -B execute.py /path/to/clean-directory T29.ipynb /path/to/fresh-T29.executed.ipynb
cmp T29.executed.ipynb /path/to/fresh-T29.executed.ipynb
```

The first two commands need no Python dependencies beyond the standard library. Open the executed copy to see the seven output cells. For interactive execution, start the notebook's kernel with the clean directory as working directory. Raw publisher and fitting replays remain in the individual experiment directories. No access to the 143 FY2025 outcomes and no frozen benchmark or sealed 75-page package modification.

## Verification receipt

A fresh CPython 3.12.16 environment installed the pinned requirements and passed pip check. Seven cells ran in real Jupyter in-process kernels in two independent processes with byte-identical executed notebooks and transcripts. The plain-Python replay yields the same [transcript](TRANSCRIPT.txt). One-byte modified, missing and extra evidence were each refused at the first cell and produced no executed notebook. The in-process kernel produced a harmless warning about enumerating local network interfaces under the sandbox; no network kernel/server, web access, participant workflow or complete historical training run was asserted. [SHA256SUMS](SHA256SUMS) pins both notebooks and their replay components.
