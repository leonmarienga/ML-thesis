"""Build the self-contained, offline fictional replay from pinned scoring dependencies."""
import argparse
import json
import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from trace import COMMON, HERE, ARMS, dependencies, produce, require

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    p.add_argument("--dependencies",type=Path,default=COMMON)
    a = p.parse_args()
    scorer,opt = dependencies(a.dependencies)
    case = json.loads((HERE/"fixture.json").read_bytes())
    traces = {arm:produce(case,arm,scorer,opt) for arm in ARMS}
    data = json.dumps(traces,sort_keys=True,ensure_ascii=True,separators=(",",":"),allow_nan=False)
    data = data.replace("<","\\u003c").replace(">","\\u003e").replace("&","\\u0026")
    template = (HERE/"viewer_template.html").read_text()
    require(template.count("@@PAYLOAD@@")==template.count("@@SCRIPT@@")==1,"Invalid viewer template")
    with a.out.open("x",encoding="utf-8",newline="\n") as f:
        f.write(template.replace("@@PAYLOAD@@",data).replace("@@SCRIPT@@",(HERE/"viewer.js").read_text()))
    print(a.out.name)

if __name__=="__main__":
    main()
