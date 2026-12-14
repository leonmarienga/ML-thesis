"""Independently reconcile the scored output of the private pinned forest script."""
from collections import Counter,defaultdict
from decimal import Decimal as D
import csv,json,sys
from pathlib import Path
p=Path(sys.argv[1])
m=json.loads((p/"metrics.json").read_text())
db=defaultdict(dict)
with (p/"predictions.csv").open() as f:
    for r in csv.DictReader(f):
        key=r["scope"],r["model"]
        assert int(r["year"])<=2024 and r["id"] not in db[key]
        db[key][r["id"]]=r
archive={(q["mode"],k):v for q in m["workbook"]["results"] for k,v in q["results"].items()}
archive.update({("signed36m_forward135",k):v for k,v in m["signed"]["results"].items()})
assert set(db)==set(archive)
out={}
for (s,k), rows in sorted(db.items()):
    ref=archive[s,k];n=len(rows);assert n==ref["n"]
    mat=[[0]*6 for _ in range(6)]
    for r in rows.values():mat[int(r["actual"])][int(r["pred"])]+=1
    correct=sum(mat[i][i] for i in range(6))
    assert mat==ref["confusion"] and correct==ref["correct"]
    f1=sum(D(2*mat[i][i])/max(1,sum(mat[i])+sum(r[i] for r in mat)) for i in range(6))/6
    mae=sum(abs(D(r["y"])-D(r["amount"])) for r in rows.values())/n
    assert abs(f1-D(str(ref["macro_f1"])))<D("1e-12") and abs(mae-D(str(ref["mae"])))<D(".00001")
    if s not in ("forward_coverage376","signed36m_forward135"):continue
    assert set(rows)==set(db[(s,"metadata" if s=="forward_coverage376" else "meta")])
    tail=sum(sum(mat[i]) for i in range(3,6))
    out.setdefault(s,{})[k]=dict(n=n,correct=correct,accuracy_pct=f"{100*D(correct)/n:.2f}",macro_f1_pct=f"{100*f1:.2f}",
        mae_usd=f"{mae:.2f}",tail_n=tail,tail_exact=sum(mat[i][i] for i in range(3,6)),
        tail_alert_hits=sum(sum(mat[i][3:]) for i in range(3,6)),tail_alerts=sum(sum(r[3:]) for r in mat))
assert m["signed"]["labelCrosscheckMismatch"]==0
print(json.dumps(dict(arms=out,verified_arms=len(archive),scored_rows=sum(map(len,db.values())),
       signed_label_crosscheck_mismatch=m["signed"]["labelCrosscheckMismatch"]),sort_keys=True,indent=2))
