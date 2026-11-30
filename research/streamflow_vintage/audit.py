"""Reconcile 2017 provisional August-flood table against dated USGS peak records."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
from decimal import Decimal
from collections import Counter

URL = "https://api.waterdata.usgs.gov/ogcapi/v1/collections/peaks/items"
CFS_TO_CMS = Decimal("0.028316846592")


def need(ok,label):
    if not ok:
        raise ValueError(label)


def row(x):
    return {"gage":x["gage"],"date":x["report_peak_day"],
            "stage_ft":Decimal(x["report_stage_ft"]),"streamflow_cfs":Decimal(x["report_discharge_cfs"])}


def read_csv(p):
    with p.open(newline="") as f:
        return [row(x) for x in csv.DictReader(f)]


def reconcile(cases,later,raw):
    want = ("00060","00065")
    record=[]
    for a in cases:
        site=a["gage"]
        p=raw/(site+".json")
        entry={"gage":site,"provisional_date":a["date"],"provisional_stage_ft":str(a["stage_ft"]),
               "provisional_discharge_cfs":str(a["streamflow_cfs"]),
               "query":f"{URL}?monitoring_location_id=USGS-{site}&water_year=2016&limit=10&f=json"}
        if not p.is_file():
            record.append({**entry,"status":"retrieval_missing"})
            continue
        b=p.read_bytes()
        parsed=json.loads(b)
        need(parsed["type"]=="FeatureCollection" and parsed["numberReturned"]==len(parsed["features"])
             and not any(x.get("rel")=="next" for x in parsed.get("links",[])),"Incomplete response")
        features=[x["properties"] for x in parsed["features"]]
        need(all(x["water_year"]==2016 and x["monitoring_location_id"]=="USGS-"+site
                 and x["parameter_code"] in want for x in features),"Response outside locked water year/site")
        entry["raw_response_sha256"]=hashlib.sha256(b).hexdigest()
        for code,n,u,key,value in [(want[0],"discharge","ft^3/s","streamflow_cfs","cfs"),
                                  (want[1],"stage","ft","stage_ft","ft")]:
            found=[x for x in features if x["parameter_code"]==code]
            if len(found)>1:
                entry[n+"_api_candidates"]=json.dumps([{k:x[k] for k in
                    ("time","value","unit_of_measure","qualifier","last_modified","time_of_day")}
                    for x in found],sort_keys=True,separators=(",",":"))
                entry[n+"_status"]="nonunique_retained_no_comparison"
                continue
            if not found:
                status="not_returned"
            else:
                x=found[0]
                v=Decimal(x["value"])
                need(x["unit_of_measure"]==u and v.is_finite(),"USGS peak units or value")
                entry[n+"_api_date"]=x["time"]
                entry[n+"_api_"+value]=str(v)
                entry[n+"_api_last_modified"]=x["last_modified"]
                entry[n+"_api_qualifier"]=x["qualifier"]
                entry[n+"_api_time_of_day"]=x["time_of_day"]
                status="same_event_day" if x["time"]==a["date"] else "event_day_differs"
                if n=="stage" and any(q in (x["qualifier"] or []) for q in ("NOTMAXGH","GHNOTASSCPKQ")):
                    status="qualified_stage_not_comparable"
                if status=="same_event_day":
                    delta=v-a[key]
                    entry[n+"_same_day_delta_"+value]=str(delta)
                    if n=="discharge":
                        entry["discharge_same_day_delta_percent"]=str((100*delta/a[key]).quantize(Decimal(".01")))
            entry[n+"_status"]=status
        record.append({**entry,"status":"retrieved"})
    need(len(later)==1,"Expected one dated 2019 reference bridge")
    x=later[0]; cur=next(v for v in record if v["gage"]==x["gage"])
    bridge={"gage":x["gage"],"day":x["date"],"2019_document_discharge_cfs":str(x["streamflow_cfs"]),
            "2019_matches_api_date_and_value":cur.get("discharge_api_date")==x["date"] and
              Decimal(cur["discharge_api_cfs"])==x["streamflow_cfs"],
            "provisional_to_current_delta_cms":str((Decimal(cur["discharge_same_day_delta_cfs"])*CFS_TO_CMS).quantize(Decimal(".01")))}
    return record,bridge


def main():
    a=argparse.ArgumentParser(description=__doc__)
    for name in ("provisional","later","raw","out"):
        a.add_argument(name,type=Path)
    d=a.parse_args()
    rows=read_csv(d.provisional)
    need(len(rows)==16 and len({r["gage"] for r in rows})==16 and
         all(r["date"].startswith("2016-08") and r["streamflow_cfs"]>0 for r in rows),"Provisional table scope")
    records,bridge=reconcile(rows,read_csv(d.later),d.raw)
    out=sorted({key for x in records for key in x})
    d.out.mkdir()
    with (d.out/"comparison.csv").open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["gage"]+[x for x in out if x!="gage"],lineterminator="\n")
        w.writeheader();w.writerows(records)
    stats={}
    for n,unit in [("discharge","cfs"),("stage","ft")]:
        status=Counter(x.get(n+"_status","missing") for x in records)
        d0={x["gage"]:x[n+"_same_day_delta_"+unit] for x in records if n+"_same_day_delta_"+unit in x
             and Decimal(x[n+"_same_day_delta_"+unit])!=0}
        stats[n]={"coverage_by_status":dict(status),"nonzero_same_day_deltas":d0}
    (d.out/"summary.json").write_text(json.dumps({"sites":len(rows),"results":stats,"denham_bridge":bridge,
         "scope":"Document vintages versus current annual API peaks, only exact day differences quantified. No validation of first public availability."},indent=2,sort_keys=True)+"\n")


if __name__=="__main__":
    main()
