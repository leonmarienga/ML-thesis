"""Build a deterministic, standard nbformat 4 notebook from marked Python cells."""
from json import dump
from pathlib import Path
from re import split
from sys import argv

directory=Path(__file__).resolve().parent
parts=split(r"^# %% (.+)\n",(directory/"cells.py").read_text(),flags=8)
assert parts[0]=="" and len(parts)==15
cells=[{"id":"title","cell_type":"markdown","metadata":{},"source":[
    "# Evidence Support and Oversight: T30/T31 replay\n",
    "Run from a directory containing the pinned INPUTS.tsv and evidence files. ",
    "This executes selected, scoped checks only; it does not rerun training or use the reserved outcomes."
]}]
for i,(title,code) in enumerate(zip(parts[1::2],parts[2::2]),1):
    cells.append({"id":f"note-{i}","cell_type":"markdown","metadata":{},"source":[f"### {title}\n"]})
    cells.append({"id":f"code-{i}","cell_type":"code","metadata":{},"source":code.rstrip().splitlines(keepends=True),
                  "outputs":[],"execution_count":None})
nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},
                              "language_info":{"name":"python","version":"3.12"}},
    "nbformat":4,"nbformat_minor":5}
with Path(argv[1]).open("x",encoding="utf-8") as f:
    dump(nb,f,indent=1,ensure_ascii=False)
    f.write("\n")
