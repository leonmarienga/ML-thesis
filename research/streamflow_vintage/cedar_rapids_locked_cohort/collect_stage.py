"""Capture the predeclared stage partition responses without scoring or fitting."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlencode

def main(frozen_warning_commit, budget):
    assert frozen_warning_commit=="ffe5006ef3549b357120adf274780a8f10004e5b"
    import hashlib
    receipt = Path("warning_result/WARNING_CHECK.json").read_bytes()
    assert hashlib.sha256(receipt).hexdigest()=="61724ce6e672c3ce3cbbe0d41e539cdd09680cf5fc8e381ea719b00af23f7b40"
    w = json.loads(receipt)
    assert w["covered_hours"] == w["planned_hours"] == 4512 and w["stage_read"] is False
    assert hashlib.sha256(Path("REQUEST_PLAN.tsv").read_bytes()).hexdigest() == "227b5ed2c7c7b2df6d197088283e4bf5bd9901533a165939db78c00efea750ae"
    root=Path("stage_captures")
    root.mkdir(exist_ok=True)
    out=[]
    with Path("REQUEST_PLAN.tsv").open() as f:
        for i,r in enumerate((r for r in csv.DictReader(f,delimiter="\t") if r["archive"]=="USGS"),1):
            d=root/f"stage-{i:02d}"
            url="https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?"+urlencode({
               "monitoring_location_id":"USGS-05464500","parameter_code":"00065",
               "datetime":r["start_utc"]+"/"+r["end_utc"],"limit":1000,"f":"json"})
            d.with_suffix(".url").write_text(url+"\n")
            o={"start":r["start_utc"],"end":r["end_utc"],"name":d.name,"url":url}
            if not (d.with_suffix(".json").is_file() and d.with_suffix(".headers").is_file()):
                if budget<=0:
                    o["status"]="not_requested"
                    out.append(o)
                    continue
                budget-=1
                tmp=d.with_suffix(".tmp")
                h=d.with_suffix(".headers")
                p=subprocess.run(["curl","-fLsS","--max-time","18","-D",str(h),url,"-o",str(tmp)],capture_output=True)
                if p.returncode:
                    o.update(status="transport_or_http",exit_code=p.returncode,diagnostic=p.stderr.decode(errors="replace").strip())
                    out.append(o)
                    continue
                tmp.rename(d.with_suffix(".json"))
            raw=d.with_suffix(".json").read_bytes()
            o["sha256"]=hashlib.sha256(raw).hexdigest()
            o["headers_sha256"]=hashlib.sha256(d.with_suffix(".headers").read_bytes()).hexdigest()
            try:
                j=json.loads(raw)
                n=len(j["features"])
                assert j["numberReturned"]==n
                o.update(status="preserved_with_next_link" if "next" in {x["rel"] for x in j["links"]} else "preserved",returned=n)
            except (KeyError,TypeError,AssertionError,ValueError) as e:
                o.update(status="unvalidated",diagnostic=type(e).__name__)
            out.append(o)
            (root/"status.json").write_text(json.dumps({"frozen_warning_commit":frozen_warning_commit,"warning_receipt_sha256":hashlib.sha256(receipt).hexdigest(),"partitions":out},indent=2,sort_keys=True)+"\n")
    (root/"status.json").write_text(json.dumps({"frozen_warning_commit":frozen_warning_commit,"warning_receipt_sha256":hashlib.sha256(receipt).hexdigest(),"partitions":out},indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    main(sys.argv[1],int(sys.argv[2]))
