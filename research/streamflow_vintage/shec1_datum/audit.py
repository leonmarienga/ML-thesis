"""Reconcile station and units; compare a fixed pre-forecast vintage witness window."""
from collections import Counter
from datetime import datetime, timedelta
from decimal import Decimal as D
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parent
LOCK={
    "nwps-station":"99ff22a214ef236cd373fdd3528f1d25922ff0b7e6ed3fcbb023496461fe2b78",
    "pilot-00065":"8f259d2e2f459c1a8d938ab9f457ea91123793a9dc8e8a2125177cf4c85008bf",
    "pilot-63160":"f8b0536d13f4b976614e99e9a756f95ed83cb56d9ad2089e7ee071fc437c922e",
    "usgs-location":"0d22d39b7e336eae4a3ec5e7307b0c8b044d23e52ca6b20a8292742b2684dbd1",
    "usgs-series":"8f0686ec775d3854c3a2ff604e8d8e7c78ca58f4cef0e39c9e72a9deefc8da7e",
}
HADS="1dd4d3c3cbe5b3befc4dc506b44e4df95fc0784ca4232c5f6dc8a739f13f4707"
LOCATION="USGS-11456000"
START=datetime.fromisoformat("2024-02-04T11:45:00+00:00")
TIMES=[(START+timedelta(minutes=15*i)).isoformat() for i in range(18)]


def req(x,msg):
    if not x:
        raise ValueError(msg)


def usgs(j,code,id_):
    result={}
    for f in j["features"]:
        p=f["properties"]
        time=p["time"]
        req((p["monitoring_location_id"],p["parameter_code"],p["time_series_id"],
             p["statistic_id"],p["unit_of_measure"],p["approval_status"])==
            (LOCATION,code,id_,"00011","ft","Approved"),("unexpected physical series",p))
        req(time not in result and time in TIMES and not p["qualifier"],("bad time/qualification",time))
        v=D(p["value"])
        req(v.is_finite(),"nonfinite")
        result[time]=(v,p["last_modified"])
    req(set(result)==set(TIMES) and j["numberReturned"]==len(TIMES),"incomplete sample")
    return result


def main():
    docs={}
    for name,h in LOCK.items():
        b=gzip.decompress((ROOT/f"{name}.json.gz").read_bytes())
        req(sha256(b).hexdigest()==h,("source identity",name))
        docs[name]=json.loads(b)
    b=Path(sys.argv[1]).read_bytes()
    req(sha256(b).hexdigest()==HADS,"HADS digest changed")
    observations={}
    for row in json.loads(gzip.decompress(b))["station_rows"]:
        t=row["observation_utc"]
        if t not in TIMES or row["code"]!="HGIRG":
            continue
        m=re.fullmatch(r"\.A SHEC1 20240204 DH\d{4}/HGIRG ([0-9.]+)",row["line"])
        req(m and t not in observations,("unexpected station observation",t))
        observations[t]=D(m.group(1))
    req(set(observations)==set(TIMES),"HADS incomplete")
    loc=docs["usgs-location"]["properties"]
    noaa=docs["nwps-station"]
    req(noaa["lid"]=="SHEC1" and noaa["usgsId"]==loc["monitoring_location_number"]=="11456000"
        and noaa["pedts"]=={"observed":"HGIRG","forecast":"HGIFE"},"crosswalk")
    series={}
    for code in ("00065","63160"):
        matches=[v["properties"] for v in docs["usgs-series"]["features"]
                 if v["properties"]["parameter_code"]==code and v["properties"]["statistic_id"]=="00011"
                 and v["properties"]["monitoring_location_id"]==LOCATION]
        req(len(matches)==1 and matches[0]["computation_identifier"]=="Instantaneous",("series not unique",code))
        series[code]=matches[0]
    req(series["63160"]["parent_time_series_id"]==series["00065"]["id"],"NAVD88 parent does not match")
    stage,elev=(usgs(docs[f"pilot-{code}"],code,series[code]["id"]) for code in series)
    rows=[]
    for t in TIMES:
        s,ls=stage[t]
        e,le=elev[t]
        h=observations[t]
        rows.append(dict(time=t, approved_stage_ft=str(s),approved_navd88_ft=str(e),hads_stage_ft=str(h),
                         navd88_minus_approved_stage_ft=str(e-s),hads_minus_approved_stage_ft=str(h-s),
                         stage_last_modified=ls,elevation_last_modified=le))
    print(json.dumps(dict(rows=rows,physical_episode_count=1,forecast_scores=0,
      usgs_altitude=loc["altitude"],usgs_vertical_datum=loc["vertical_datum"],
      nwps_zero_datum=noaa["inundation"]["zeroDatum"],nwps_datums=noaa["datums"],
      navd88_minus_approved_stage=dict(Counter(r["navd88_minus_approved_stage_ft"] for r in rows)),
      hads_minus_approved_stage=dict(Counter(r["hads_minus_approved_stage_ft"] for r in rows)),
      navd88_series=series["63160"]["id"],stage_series=series["00065"]["id"],
      issue_vintage_datum_certified=False,first_receipt_certified=False),sort_keys=True,indent=2))


if __name__=="__main__":
    main()
