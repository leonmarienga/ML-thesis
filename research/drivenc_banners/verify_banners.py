"""Audit the archived index and exercise teaching-only rule fixtures."""
import csv
from datetime import date
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

P=Path(__file__).parent
pdf=Path(sys.argv[1])
raw=pdf.read_bytes()
assert len(raw)==715966
digest=hashlib.sha256(raw).hexdigest()
assert digest=="0661e8cfe53a9af78193e955f9b6958f572eedafd4e28b41020d05215d323c87"
doc=subprocess.run(["pdftotext","-layout",str(pdf),"-"],check=True,capture_output=True,text=True).stdout
pages=doc.split("\f")[:-1]
assert len(pages)==6
found=[]
for page in pages:
    for match in re.finditer(r"^[ ]*(\d{1,2}/\d{1,2})(?:-(\d{1,2}/\d{1,2}))? Special Alert Message(?: 2)?:",page,re.M):
        fmt=lambda s:date(2024,*map(int,s.split("/"))).isoformat()
        found.append((fmt(match[1]),fmt(match[2] or match[1])))
with (P/"notice-index.csv").open(newline="") as f:
    index=list(csv.DictReader(f))
assert [(r["notice_start"],r["notice_end"]) for r in index]==found
assert [r["id"] for r in index if r["clock"]=="same_day_unordered"]==["b11","b12"]
for i, text in enumerate(pages,1):
    if i==2:
        assert "not listed on DriveNC.gov" in text and "local and hurricane response traffic" in text
        assert "cannot get from North Carolina to TN via I-40 or I-26" in text
    if i==6:
        assert text.count("Trucks over 30 feet should NOT use") == 3
        assert text.count("Vehicles under 30 feet may use")==2
assert pages[4].count("Vehicles under 30 feet may use")==1

def classify(n,edge,purpose,length):
    physical="unknown"; rule="unresolved"
    if n=="b03" and purpose=="ordinary":
        rule="blocked"
    if n=="b04":
        if edge in {"i40_nc_to_tn","i26_nc_to_tn"}: physical="closed"
        if purpose in {"local","response"}: rule="passes_this_rule"
        elif purpose=="ordinary": rule="blocked"
    if n in {"b10","b11","b12"} and edge=="truck_flag" and length is not None:
        if length<30:rule="passes_this_rule"
        elif length>30:rule="excluded_by_banner"
    return physical, rule, "blocked" if physical=="closed" or rule=="blocked" else "hold"

with (P/"fixtures.csv").open(newline="") as f:
    cases=list(csv.DictReader(f))
assert len({c["case"] for c in cases})==len(cases)==14
for row in cases:
    actual=classify(row["notice"],row["edge"],row["purpose"],int(row["length_ft"]) if row["length_ft"] else None)
    assert actual==tuple(row[k] for k in ("physical","rule","decision")),(row["case"],actual)
    assert actual[2]!="eligible"
print(json.dumps({"archive_sha256":digest,"pages":len(pages),"banner_headings":len(found),"fictional_fixtures_passed":len(cases),"same_day_unordered":2,"eligible_edge_inferences":0},sort_keys=True,indent=2))
