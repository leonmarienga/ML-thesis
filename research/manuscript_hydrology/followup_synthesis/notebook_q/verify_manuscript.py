"""Independently compare the notebook's source and final Markdown stream to the manuscript."""
import json, re, sys
from pathlib import Path

source, executed, manuscript = (Path(x) for x in sys.argv[1:])
a,b=(json.loads(p.read_text(encoding="utf-8")) for p in (source,executed))
norm=lambda obj:[(c["id"],c["cell_type"],"".join(c["source"])) for c in obj["cells"]]
assert norm(a)==norm(b)
src=[c for c in a["cells"] if c["cell_type"]=="code"]
cells=[c for c in b["cells"] if c["cell_type"]=="code"]
assert len(cells)==8 and all(c["execution_count"] is None and not c["outputs"] for c in src)
assert [c["execution_count"] for c in cells]==list(range(1,9))
table=cells[-1]
assert table["id"]=="table" and len(table["outputs"])==1
stream=table["outputs"][0]
assert (stream["output_type"],stream["name"])==("stream","stdout")
rows="".join(stream["text"]).splitlines()
section=manuscript.read_text(encoding="utf-8").split("## Appendix Q ",1)[1]
paper=re.search(r"(?m)^\| Question \| Selected result \| Boundary \| Evidence \|\n(?:^\|[^\n]+\n){7}",section)
assert paper and rows==paper.group(0).splitlines() and len(rows)==8
assert sum(r.count("https://github.com/leonmarienga/ML-thesis/blob/") for r in rows)==7
print("All six Appendix Q rows, four columns and seven evidence links exactly match the manuscript; source cells match the executed notebook.")
