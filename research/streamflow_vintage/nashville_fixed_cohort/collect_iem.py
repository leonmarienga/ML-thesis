"""Bring exact IEM archive responses into local staging, with bounded requests."""
import csv
from datetime import datetime, timedelta
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import urlencode
from zipfile import ZipFile, BadZipFile

HOUR = timedelta(hours=1)
DAY = 24 * HOUR
ROOT = Path("iem_captures")
ROOT.mkdir(exist_ok=True)
PROVENANCE = ROOT / "state.jsonl"
seen = set()

def collect(pil, start, stop, budget):
    key = f"{pil}_{start:%Y%m%d%H}_{stop:%Y%m%d%H}"
    base = ROOT / key
    raw_path, header_path = base.with_suffix(".body"), base.with_suffix(".headers")
    url = "https://mesonet.agron.iastate.edu/cgi-bin/afos/retrieve.py?" + urlencode({
        "pil":pil, "center":"KOHX", "sdate":start.strftime("%Y-%m-%dT%H:%MZ"),
        "edate":stop.strftime("%Y-%m-%dT%H:%MZ"), "fmt":"zip", "limit":100})
    base.with_suffix(".url").write_text(url + "\n")
    if budget[0] <= 0:
        return {"state":"budget_reached", "partition":key}
    if raw_path.exists() and header_path.exists():
        b = raw_path.read_bytes()
    else:
        budget[0] -= 1
        tmp = base.with_suffix(".tmp")
        header_tmp = base.with_suffix(".tmp-header")
        p = subprocess.run(["curl","-fLsS","--max-time","18","-D",str(header_tmp),url,"-o",str(tmp)],capture_output=True)
        if p.returncode != 0:
            return {"state":"http_or_transport_failure","partition":key,"curl_exit":p.returncode,
                    "diagnostic":p.stderr.decode(errors="replace").strip()}
        tmp.replace(raw_path)
        header_tmp.replace(header_path)
        b = raw_path.read_bytes()
    status = {"partition":key,"sha256":sha256(b).hexdigest()}
    try:
        with ZipFile(BytesIO(b)) as z:
            items = z.infolist()
            status["members"] = len(items)
            if len(items) >= 100:
                status["state"] = "capped"
            else:
                status["state"] = "zip_response"
                status["matching_member_keys"] = []
                status["boundary_duplicates"] = 0
                for item in items:
                    m = re.fullmatch(pil + r"_(\d{12})\.txt", item.filename)
                    if not m:
                        raise ValueError(f"Unexpected filename {item.filename}")
                    t = datetime.strptime(m[1], "%Y%m%d%H%M").replace(tzinfo=start.tzinfo)
                    if not start <= t <= stop:
                        raise ValueError(f"Unexpected timestamp {item.filename}")
                    data = z.read(item)
                    if t == stop:
                        # Exclude trailing edge here; it belongs to the next request.
                        status["boundary_duplicates"] += 1
                    elif re.search(rb"(?m)^/NAST1\.", data):
                        token = item.filename + ":" + sha256(data).hexdigest()
                        status["matching_member_keys"].append(token)
                        seen.add(token)
    except (BadZipFile, ValueError) as e:
        status["state"]="unvalidated_response"
        status["diagnostic"]=str(e)
    return status

def run(pil, start, stop, budget):
    status=collect(pil,start,stop,budget)
    with PROVENANCE.open("a") as out:
        print(json.dumps(status, sort_keys=True),file=out)
    if status["state"]=="capped" and stop-start > HOUR:
        stride=DAY if stop-start > DAY else HOUR
        while start < stop and budget[0] > 0:
            end=min(stop,start+stride)
            run(pil,start,end,budget)
            start=end

def main(max_new):
    PROVENANCE.write_text("")
    budget=[max_new]
    with Path("REQUEST_PLAN.tsv").open() as f:
        for row in csv.DictReader(f,delimiter="\t"):
            if row["archive"]!="IEM":
                continue
            run(row["entity"].split("/")[0], datetime.fromisoformat(row["start_utc"]),
                datetime.fromisoformat(row["end_utc"]), budget)
    print(json.dumps({"network_calls":max_new-budget[0],"distinct_matched_ids":len(seen)}))

if __name__=="__main__":
    import sys
    main(int(sys.argv[1]))
