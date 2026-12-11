"""Descriptive validation of transcribed DR-1604 record images only."""
import csv
from datetime import date
from decimal import Decimal
import json
from pathlib import Path

with Path("FORMS.csv").open() as f:
    rows=list(csv.DictReader(f))
groups={}
pages={}
for r in rows:
    index=int(r.pop("pdf_page"))
    assert int(r.pop("printed_page"))==index-4
    k=(r["declaration"],r["mission"],r["amendment"])
    if k in groups and groups[k]!=r:
        raise ValueError("Conflicting duplicate action evidence: "+str(k))
    groups[k]=r
    pages.setdefault(k,[]).append(index)
raw=sum(Decimal(r["action_usd"]) for r in rows)
selected=sum(Decimal(r["action_usd"]) for r in groups.values())
t=Decimal("50000000.00")
print(json.dumps({
    "pages":len(rows),"distinct_documented_actions":len(groups),
    "unique_action_rows":[{**groups[k],"pdf_copies":pages[k]} for k in sorted(groups)],
    "approval_to_obligation_calendar_days":sorted({
        (date.fromisoformat(r["obligation_date"])-date.fromisoformat(r["approval_date"])).days
         for r in groups.values()}),
    "all_copy_naive_sum_usd":str(raw),"deduplicated_action_sum_usd":str(selected),
    "crosses_50m": {"all_copy_naive":raw>=t,"deduplicated_actions":selected>=t},
    "admitted_final_net_declaration_labels":0
},indent=2,sort_keys=True))
