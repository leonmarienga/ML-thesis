"""Deterministically turn the auditable cell source into a Jupyter notebook."""
import json
from pathlib import Path
import re
import sys
root = Path(__file__).resolve().parent
b = (root/'cells.py').read_text()
parts = re.split(r'^# %% (.*)\n',b,flags=re.M)
assert parts[0] == '' and len(parts)==13
def cell(kind,text,i):
    d={'cell_type':kind,'id':f'admissibility-{i:02d}','metadata':{},'source':text.rstrip().splitlines(keepends=True)}
    if kind=='code': d.update(execution_count=None,outputs=[])
    return d
intro = '# Reproduce Table T28: Evidence Admissibility\n\nRun all six cells in a checkout containing the pinned evidence, or use the clean archive instructions. This replays typed Dadia and Irma documentary extracts and fictional wildfire observations. It does not download publisher binaries, fit any model, produce operational forecasts, or access FY2025 outcomes.'
cells=[cell('markdown',intro,0)]
for j,(title,code) in enumerate(zip(parts[1::2],parts[2::2],strict=True),1):
    cells += [cell('markdown','## '+title,2*j-1),cell('code',code,2*j)]
nb=dict(nbformat=4,nbformat_minor=5,cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
Path(sys.argv[1]).write_text(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
