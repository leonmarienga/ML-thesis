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
    d={'cell_type':kind,'id':f'joint-{i:02d}','metadata':{},'source':text.rstrip().splitlines(keepends=True)}
    if kind=='code': d.update(execution_count=None,outputs=[])
    return d
intro = '# Reproduce Table T27: Joint Baseline diagnostics\n\nOpen this notebook in a thesis repository checkout containing the pinned research files, then restart the kernel and run all cells. The four streams start from published archives in this repository: transcribed bulletin metadata, derived geometry ledgers, and two fictional ledgers. The code checks those ledgers and recomputes the table. It does not download PDFs or KML, score new geometry, train models, or read FY2025 outcomes.'
cells=[cell('markdown',intro,0)]
for j,(title,code) in enumerate(zip(parts[1::2],parts[2::2],strict=True),1):
    cells += [cell('markdown','## '+title,2*j-1),cell('code',code,2*j)]
nb=dict(nbformat=4,nbformat_minor=5,cells=cells,metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python'}})
Path(sys.argv[1]).write_text(json.dumps(nb,indent=1,ensure_ascii=False)+'\n')
