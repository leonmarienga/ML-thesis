import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

root=Path(__file__).resolve().parent.parent
if not (root/"personnel.py").exists():
    root = root/"wildfire_imsr_validation"
sys.path.insert(0,str(root))
from personnel import ISSUE, NUM, REGIONS, TABLE, parse

def expect_hash(p,h):
    if sha256(p.read_bytes()).hexdigest()!=h: raise ValueError(f"pinned input mismatch: {p.name}")

def pdf(p,page,mode):
    return subprocess.check_output(["pdftotext","-f",str(page),"-l",str(page),mode,str(p),"-"],timeout=12).decode().split("\f")[0]

def crosscheck(text,expected):
    lines=text.splitlines()
    t=lines.index(TABLE)
    data={}
    for line in lines[t+1:]:
        words=line.split()
        if not words:
            continue
        k=words[0]
        if k=="Total" and len(words)>1:
            break
        if k in REGIONS:
            if k in data or len(words)!=8 or not all(re.fullmatch(NUM,v) for v in words[1:7]):
                raise ValueError("separate raw extraction disagrees")
            data[k]=int(words[6].replace(",",""))
    if data!=expected:
        raise ValueError("separate raw extraction disagrees")

if __name__=="__main__":
    base=Path(sys.argv[1])
    out=Path(sys.argv[2])
    out.mkdir(exist_ok=True)
    expect_hash(root/"personnel.py","d9a8b2d3be5ccfdc75a14a5910d0e62aec63316492942da68cb72b29d290bcf8")
    source=base/"source-ledger.jsonl"
    panel=base/"personnel.csv"
    expect_hash(source,"9a94143267f96ad5a640f9272a8c6d7f0c97a27831bf45e4afe7ff12098b8482")
    expect_hash(panel,"91d9f6c3c10dc541c5a1b195031e93bf48faeffee9cc48b3f839590e7951bf78")
    selected=[r for line in source.read_text().splitlines() if (r:=json.loads(line))["reason"]=="table_header_unresolved"]
    assert len(selected)==14 and all(r["report_date"].startswith("2022-") for r in selected)
    results,accepted=[],[]
    for r in selected:
        d=r["report_date"]
        p=Path(sys.argv[3])/f"{d}.pdf"
        expect_hash(p,r["pdf_sha256"])
        row={"report_date":d,"source_sha256":r["pdf_sha256"],"page":2,"status":"","reason":""}
        try:
            times=list(ISSUE.finditer(pdf(p,1,"-layout")))
            if len(times)!=1: raise ValueError("page-one issue header ambiguous")
            _,values=parse(times[0].group()+"\n"+pdf(p,2,"-layout"),d)
            crosscheck(pdf(p,2,"-raw"),values)
        except (ValueError,subprocess.SubprocessError) as e:
            row.update(status="retained_exclusion",reason=str(e))
        else:
            row["status"]="added"
            accepted.extend((d,x,str(values[x])) for x in REGIONS)
        results.append(row)
    with panel.open(newline="") as f:
        rows=list(csv.reader(f))
    with (out/"personnel.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(rows[0])
        w.writerows(sorted([tuple(x) for x in rows[1:]]+accepted))
    with (out/"page2-ledger.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(results[0]),lineterminator="\n");w.writeheader();w.writerows(results)
