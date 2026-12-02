"""Reduce exact-event ComCat responses to a value-free ShakeMap metadata ledger."""
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import sys

IDS=("ci38457511","nc73821036","us6000f02w")
LOCK="f05afa37914827f58c60a06238fc26124b12752e318be611d86d2542d6838288"
BASE="https://earthquake.usgs.gov/fdsnws/event/1/query?format=geojson&eventid={event}&producttype=shakemap&includesuperseded={flag}"

def require(ok, why):
    if not ok:
        raise ValueError(why)

def take(root, event, flag):
    b=(root/f"{event}-{flag}.full.json").read_bytes()
    require(len(b)<=32_000_000,"unexpected response size")
    raw=json.loads(b)
    p=raw["properties"]
    require(raw["type"]=="Feature" and event in p["ids"].split(",") and raw["id"] in p["ids"].split(","),"event identity")
    require(datetime.fromtimestamp(p["time"]/1000,timezone.utc).year<2025,"out-of-scope origin")
    rows=[]
    for entry in p["products"]["shakemap"]:
        q=entry.get("properties",{})
        require(entry["type"]=="shakemap" and entry["status"] in {"UPDATE","DELETE"},"unexpected product")
        r={k:entry[k] for k in ("source","code","updateTime","status","preferredWeight")}
        for k in ("version","process-timestamp","eventsource","eventsourcecode"):
            r[k]=q.get(k)
        require(isinstance(r["updateTime"],int),"clock")
        rows.append(r)
    return (raw["id"],p["time"]),rows,{"url":BASE.format(event=event,flag=flag),"sha256":sha256(b).hexdigest(),"bytes":len(b)}

def track(row):
    return row["source"],row["code"]

def ms(row):
    return row["updateTime"]

def heads(rows,t):
    found={}
    for r in rows:
        if ms(r)<=t and (track(r) not in found or ms(r)>ms(found[track(r)])):
            found[track(r)]=r
    return found

def check(ledger):
    out={}
    for event,e in ledger.items():
        rows=e["history"]
        current=e["current"]
        origin=e["origin_ms"]
        require(len({(track(r),ms(r)) for r in rows})==len(rows),"ambiguous track clock")
        h=heads(rows,max(map(ms,rows)))
        require(sorted((r for r in h.values() if r["status"]=="UPDATE"),key=track)==sorted(current,key=track),
                "current stream differs from archived track heads")
        now=max(current,key=lambda r:(r["preferredWeight"],ms(r)))
        cuts=[]
        for m in (15,60,1440):
            h=heads(rows,origin+m*60_000)
            eligible=[r for r in h.values() if r["status"]=="UPDATE"]
            cuts.append({"minutes_after_retrospective_origin":m,"archive_eligible_tracks":len(eligible),
                         "eligible":[[r["source"],r["code"],r["version"],ms(r)] for r in sorted(eligible,key=track)],
                         "withdrawn_tracks":sum(r["status"]=="DELETE" for r in h.values()),
                         "current_preferred_too_late":ms(now)>origin+m*60_000})
        update=[r for r in rows if r["status"]=="UPDATE"]
        process=[r for r in update if r["process-timestamp"]]
        after=[r for r in process if datetime.fromisoformat(r["process-timestamp"].replace("Z","+00:00")).timestamp()*1000>ms(r)]
        out[event]={"total_archived_entries":len(rows),"tracks":len(set(map(track,rows))),
                    "archive_deletes":sum(r["status"]=="DELETE" for r in rows),
                    "first_update_seconds_after_origin":(min(map(ms,update))-origin)/1000,
                    "current_preferred":{**now,"seconds_after_origin":(ms(now)-origin)/1000},
                    "updates_with_native_process_timestamp":len(process),
                    "process_clock_after_update_count":len(after),"cutoffs":cuts}
    return out

def main(root,out):
    require(sha256(Path(__file__).with_name("PROTOCOL.md").read_bytes()).hexdigest()==LOCK,"protocol changed")
    ledger={}
    for e in IDS:
        k,r,a=take(root,e,"true")
        j,c,b=take(root,e,"false")
        require(k==j,"origin changed between companion archive snapshots")
        ledger[e]={"canonical_id":k[0],"origin_ms":k[1],"history":r,"current":c,"queries":{"history":a,"current":b}}
    out.mkdir(exist_ok=False)
    for name,obj in (("ledger",ledger),("summary",check(ledger))):
        (out/f"{name}.json").write_text(json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n")

if __name__=="__main__":
    main(*(Path(p) for p in sys.argv[1:]))
