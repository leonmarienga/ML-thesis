import csv
from datetime import date
from pathlib import Path

p=Path(__file__).with_name("SOURCES.tsv")
with p.open(newline="") as f:
    rows={r["id"]:r for r in csv.DictReader(f,delimiter="\t")}
assert len(rows)==8
def d(x):
    return date.fromisoformat(x)
anchor=d(rows["FR_initial"]["event_date"])
offset={k:(d(r["document_date"])-anchor).days for k,r in rows.items()}
assert offset==dict(photo_26=-2,video_27=-2,photo_27=-1,DLA_own=7,DLA_mirror=14,DLA_staging=18,FEMA_map=7,FR_initial=26)
for k,r in rows.items():
    if r["event_date"]:
        assert d(r["event_date"])<=d(r["document_date"])
assert (d(rows["DLA_own"]["document_date"])-d(rows["DLA_own"]["event_date"])).days==9
assert (d(rows["DLA_mirror"]["document_date"])-d(rows["DLA_mirror"]["event_date"])).days==16
assert rows["DLA_own"]["fact_group"]==rows["DLA_mirror"]["fact_group"]
assert rows["video_27"]["fact_group"]==rows["photo_26"]["fact_group"]==rows["photo_27"]["fact_group"]=="maxwell_staging"
assert not any(r["root_assignment_id"]!="unknown" for r in rows.values())
assert [sum(x < day for x in offset.values()) for day in (1,7,30)]==[3,3,8]
assert [sum(x <= day for x in offset.values()) for day in (1,7,30)]==[3,5,8]
print("Eight dated records; day-7 same-calendar-date handling changes candidate documents from 3 to 5; zero root IDs.")
