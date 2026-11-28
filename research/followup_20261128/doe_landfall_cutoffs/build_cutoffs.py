#!/usr/bin/env python3
"""Verify pre-selected NHC study anchors and emit cutoff clocks, never outage outcomes."""
import argparse
import csv
import hashlib
import re
import subprocess
from datetime import datetime,timedelta
from pathlib import Path

ROOT="https://prod-west-nhc.woc.noaa.gov"
BASE=Path(__file__).resolve().parent

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def emit(p,rows):
    with p.open("w",newline="") as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(rows)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("raw",type=Path);p.add_argument("out",type=Path);a=p.parse_args()
    with (BASE/"anchor-input.csv").open(newline="") as f: records=list(csv.DictReader(f))
    source_paths=set((BASE/"source-paths.txt").read_text().splitlines())
    assert len(records)==len(source_paths)==13
    assert len({r["event"] for r in records})==13
    anchors=[]; cutoffs=[]; raw=[]
    for r in records:
        y=r["storm_id"][-4:]
        assert 2019<=int(y)<=2024
        event,dt=r["event"],r["anchor_utc"]
        origin=datetime.fromisoformat(dt.replace("Z","+00:00"))
        assert origin.year==int(y)
        name=f'{r["storm_id"]}_{event}.pdf'
        relative=f"/data/tcr/{name}"
        assert relative in source_paths
        index=a.raw/f"{y}.html"
        assert f'href="{relative}"' in index.read_text()
        source=a.raw/name
        i=int(r["pdf_page"])
        txt=subprocess.check_output(["pdftotext","-f",str(i),"-l",str(i),"-layout",str(source),"-"],text=True)
        ls=txt.splitlines()
        row=re.compile(r"^\s*"+origin.strftime("%d")+r"\s*/\s*"+origin.strftime("%H%M")
                       +r"\s+[\d.]+\s+[\d.]+\s+\d{3,4}\s+"+r["wind_kt"]+r"\b")
        evidence=[]
        for j,l in enumerate(ls):
            if not row.search(l):continue
            # Most landfall labels wrap above/below the narrow data row.
            block=" ".join(" ".join(ls[max(0,j-2):j+4]).split())
            if "landfall" in block.lower() and r["local_label"].lower() in block.lower():evidence.append(j+1)
        if len(evidence)!=1:
            raise ValueError((event,i,evidence))
        anchors.append({k:r[k] for k in ("event","cohort","storm_id","anchor_utc","jurisdiction","place","pdf_page","wind_kt")}
                       |dict(pdf_url=ROOT+relative,pdf_sha256=sha(source),season_index_sha256=sha(index)))
        for lead in (24,48,72):
            t=origin+timedelta(hours=lead)
            cutoffs.append(dict(event=event,cohort=r["cohort"],anchor_utc=dt,lead_hours=lead,
               research_cutoff_utc=t.strftime("%Y-%m-%dT%H:%MZ"),
               oldest_observation_utc_inclusive=(t-timedelta(hours=24)).strftime("%Y-%m-%dT%H:%MZ"),
               issue_observation_availability_status="not_evaluated"))
    assert sum(x["cohort"]=="archive" for x in anchors)==12 and len(cutoffs)==39
    a.out.mkdir(exist_ok=False)
    emit(a.out/"landfall-anchors.csv",anchors)
    emit(a.out/"research-cutoffs.csv",cutoffs)
    print("13 source-page landfall checks; 39 prespecified cutoff rows; no bulletin exposure or observations.")
if __name__=="__main__":main()
