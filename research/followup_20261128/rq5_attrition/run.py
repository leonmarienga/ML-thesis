import csv, json, sys
from fractions import Fraction as F
from pathlib import Path
d = json.loads(Path(__file__).with_name("FIXTURE.json").read_text(), parse_float=F)
w=csv.writer(sys.stdout,lineterminator="\n")
w.writerow(["mask","missing_A","missing_B","complete_pairs","lower","upper","complete_pair_mean","zero_fill"])
for k, raw in d["masks"].items():
    missing={tuple(a) for a in raw}
    assert len(missing)==len(raw)
    A=sum(v for i,row in enumerate(d["A"]) for j,v in enumerate(row) if ("A",i,j) not in missing)
    B=sum(v for i,row in enumerate(d["B"]) for j,v in enumerate(row) if ("B",i,j) not in missing)
    a=sum(x[0]=="A" for x in missing)
    b=len(missing)-a
    good=[i for i in range(3) if i not in {x[1] for x in missing}]
    cc=F(sum(sum(d["A"][i])-sum(d["B"][i]) for i in good),len(good)*3)
    w.writerow([k,a,b,len(good),F(A-B-b,9),F(A-B+a,9),cc,F(A-B,9)])
