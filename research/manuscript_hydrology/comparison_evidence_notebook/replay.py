"""Execute notebook code cells with standard Python; do not claim Jupyter kernel execution."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
import argparse, io, json, os
parser=argparse.ArgumentParser()
parser.add_argument("--check",action="store_true")
parser.add_argument("--legacy",type=Path)
a=parser.parse_args()
root=Path(__file__).resolve().parent
def execute(source, scope, dirname, label):
    out=io.StringIO()
    orig=Path.cwd()
    try:
        os.chdir(dirname)
        with redirect_stdout(out): exec(compile(source,label,"exec"),scope)
    finally:
        os.chdir(orig)
    if not out.getvalue(): raise ValueError("Empty output: "+label)
    return out.getvalue()

if a.legacy:
    path=a.legacy.resolve()
    nb=json.loads((path/"Evidence_Companion.executed.ipynb").read_bytes())
    scope={"__name__":"__main__"}
    results=[]
    for c in nb["cells"]:
        if c["cell_type"]!="code": continue
        expected="".join(x for o in c["outputs"] if o["output_type"]=="stream" for x in o["text"])
        value=execute("".join(c["source"]),scope,path,c["id"])
        if value!=expected: raise ValueError("Legacy output changed at "+c["id"])
        results.append(value)
    assert len(results)==17
    assert "".join(results)==(path/"TRANSCRIPT.txt").read_text()
    print("Legacy evidence: 17 cell outputs and transcript replay exactly in isolated Python.")

m=(root/"ADDON_INPUTS.json").read_bytes()
actual=sha256(m).hexdigest()
assert actual==(root/"ADDON_MANIFEST_SHA256.txt").read_text().strip()
assert sorted(x for x in (root/"addon_cells.py").read_text().split("# %%\n")[0].splitlines() if x)==[]
snippets=(root/"addon_cells.py").read_text().split("# %%\n")[1:]
titles=("Verify exact inputs","Matched funding comparison guard","Fictional case register","Llano results readback (report only)")
def md(id,text): return dict(cell_type="markdown",id=id,metadata={},source=text)
nb={"cells":[md("readme","# Additional offline evidence checks\n\nFour cells run in an isolated standard Python process, with Node.js for software checks. This is a Jupyter-compatible notebook file, not a Jupyter-kernel or browser receipt. The Llano block verifies archived summaries, not physical model execution. No FY2025 outcomes or participant data.")],
    "metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},
                "language_info":{"name":"python"},"execution_mode":"isolated standard Python, no Jupyter kernel"},
    "nbformat":4,"nbformat_minor":5}
scope={"__name__":"__main__"}
lines=[]
for i,(title,source) in enumerate(zip(titles,snippets,strict=True),1):
    source=source.strip()
    v=execute(source,scope,root,f"addon-{i}")
    lines.append(v)
    nb["cells"].extend([md(f"title-{i}","## "+title),
       dict(cell_type="code",id=f"addon-{i}",metadata={},source=source,
         execution_count=i,outputs=[dict(output_type="stream",name="stdout",text=v)])])
data=json.dumps(nb,ensure_ascii=False,sort_keys=True,indent=2)+"\n"
for name,value in (("Comparison_Evidence.executed.ipynb",data),("ADDON_TRANSCRIPT.txt","".join(lines))):
    p=root/name
    if a.check:
        if p.read_text()!=value: raise ValueError("Output differs: "+name)
    else: p.write_text(value)
print("Additional evidence: four code cells executed; archived notebook and transcript are deterministic.")
