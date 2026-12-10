"""Serialize a notebook with fixed cell IDs; no notebook dependencies needed."""
import json
from pathlib import Path
import re
import sys

here=Path(__file__).resolve().parent
body=(here/'cells.py').read_text(encoding='utf-8')
pieces=re.split(r'(?m)^# %% (.+)\n',body)
assert not pieces[0] and len(pieces)==15
cells=[]
def markdown(text,id):
    return dict(cell_type='markdown',id=id,metadata={},source=text.splitlines(keepends=True))
cells.append(markdown('# Table T29: evidence units and validation\n\nSet the kernel working directory to the folder containing INPUTS.tsv and evidence/. Replays typed evidence and fictional results, not publisher acquisition, solver fitting, historical model retraining, or a participant study.\n','intro'))
for i,(title,source) in enumerate(zip(pieces[1::2],pieces[2::2]),1):
    cells.append(markdown('## '+title+'\n',f'm-{i}'))
    cells.append(dict(cell_type='code',id=f'c-{i}',metadata={},source=(source.strip()+'\n').splitlines(keepends=True),outputs=[],execution_count=None))
nb=dict(cells=cells,metadata=dict(kernelspec=dict(display_name='Python 3',language='python',name='python3')),
        nbformat=4,nbformat_minor=5)
with Path(sys.argv[1]).open('x',encoding='utf-8') as f:
    f.write(json.dumps(nb,indent=1,ensure_ascii=False,sort_keys=True)+'\n')
