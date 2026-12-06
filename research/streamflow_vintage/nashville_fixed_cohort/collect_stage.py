"""Capture the predeclared stage partition responses without scoring or fitting."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlencode

def main(frozen_warning_commit, budget):
    assert len(frozen_warning_commit)==40
    root=Path("stage_captures")
    root.mkdir(exist_ok=True)
    out=[]
    with Path("REQUEST_PLAN.tsv").open() as f:
        for i,r in enumerate((r for r in csv.DictReader(f,delimiter="\t") if r["archive"]=="USGS"),1):
            d=root/f"stage-{i:02d}"
            url="https://api.waterdata.usgs.gov/ogcapi/v1/collections/continuous/items?"+urlencode({
               "monitoring_location_id":"USGS-03431500","parameter_code":"00065",
               "datetime":r["start_utc"]+"/"+r["end_utc"],"limit":1000,"f":"json"})
            d.with_suffix(".url").write_text(url+"\n")
            o={"start":r["start_utc"],"end":r["end_utc"],"name":d.name,"url":url}
            if not d.with_suffix(".json").is_file():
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
            try:
                j=json.loads(raw)
                n=len(j["features"])
                assert j["numberReturned"]==n
                o.update(status="preserved_with_next_link" if "next" in {x["rel"] for x in j["links"]} else "preserved",returned=n)
            except (KeyError,TypeError,AssertionError,ValueError) as e:
                o.update(status="unvalidated",diagnostic=type(e).__name__)
            out.append(o)
            (root/"status.json").write_text(json.dumps({"frozen_warning_commit":frozen_warning_commit,"partitions":out},indent=2,sort_keys=True)+"\n")
    (root/"status.json").write_text(json.dumps({"frozen_warning_commit":frozen_warning_commit,"partitions":out},indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    main(sys.argv[1],int(sys.argv[2]))
