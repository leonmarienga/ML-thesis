"""Audit a fixed in-window archive comparison; do not infer a release or sample time."""
import csv
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def main(pdf, gauge):
    psha,gsha=digest(pdf),digest(gauge)
    assert psha=="888e810e57d9f99b4edca8ac077daef8809d3b08f20cb1837a86d0a48574b97d"
    assert gsha=="34997cee1c1f0577b032c4c98c4782781a12c2b32decc0ea72f0e7ec90c6295b"
    doc=subprocess.check_output(["pdftotext","-layout",pdf,"-"],text=True)
    meta=subprocess.check_output(["pdfinfo","-isodates",pdf],text=True)
    issued=datetime.strptime(re.search(r"Issued: (.*)",doc)[1].strip(),"%I:%M %p %B %d, %Y")
    created=re.search(r"(?m)^CreationDate:\s+(.*)$",meta)[1].strip()
    assert created=="2026-11-11T08:25:18-07"
    amount=Decimal(re.search(r"08GA076\) is flowing at ([\d.]+) m3/s",doc)[1])
    issue_utc=issued.replace(tzinfo=timezone(timedelta(hours=-7))).astimezone(timezone.utc)
    stale_utc=issued.replace(tzinfo=timezone(timedelta(hours=-8))).astimezone(timezone.utc)
    start=issue_utc-timedelta(minutes=30)
    with open(gauge,encoding="utf-8-sig",newline="") as f:
        records=list(csv.reader(f))
    assert records[0][:4]==[" ID","Date","Parameter/Paramètre","Value/Valeur"]
    rows=records[1:]; assert len(rows)==13
    vals={}
    for i,row in enumerate(rows):
        assert len(row)==9 and row[0]=="08GA076" and row[2]=="47" and row[6]=="Provisional/Provisoire"
        assert (row[4],row[7])==("20","20")
        t=datetime.fromisoformat(row[1]); assert row[1].endswith("Z") and t==start+i*timedelta(minutes=5)
        vals[t]=Decimal(row[3])
    assert len(vals)==13 and amount not in vals.values()
    assert issue_utc in vals and stale_utc not in vals
    print(json.dumps(dict(
        pdf_sha256=psha,csv_sha256=gsha,metadata_created=created,
        bulletin_issue_assuming_local=issue_utc.isoformat(),old_offset=stale_utc.isoformat(),
        reported_flow_m3s=str(amount),archive_at_issue_m3s=str(vals[issue_utc]),
        reported_minus_archive_at_issue=str(amount-vals[issue_utc]),
        min_archive_m3s=str(min(vals.values())),max_archive_m3s=str(max(vals.values())),
        matches_at_reported_precision=0,rows=len(vals),approval="Provisional",
        first_public_receipt_proven=False,gauge_sample_used_by_bulletin_identified=False),
        sort_keys=True,indent=2))
if __name__=="__main__":
    main(*sys.argv[1:])
