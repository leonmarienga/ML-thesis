"""Independent checks based on separately read Section VII fields."""
import json
from pathlib import Path

x=json.loads(Path("RESULTS.json").read_text())
verified={"1604DR-MS-AID-01":(144000,[120,123,124],"1509-32737"),
          "1604DR-MS-AID-02":(1100000,[119,122,125],"1509-32739"),
          "1604DR-MS-AID-03":(17050000,[118,121,126],"1509-32740")}
from decimal import Decimal
seen=set()
total=0
copied=0
for row in x["unique_action_rows"]:
    m=row["mission"]
    assert m not in seen
    seen.add(m)
    val,pp,rq=verified[m]
    assert row["pdf_copies"]==pp and row["request"]==rq and row["amendment"]=="00"
    assert row["approval_date"]=="2005-09-03" and row["obligation_date"]=="2005-09-13"
    assert Decimal(row["action_usd"])==Decimal(row["cumulative_usd"])==val
    total+=val
    copied+=val*len(pp)
assert seen==verified.keys() and x["pages"]==9 and x["distinct_documented_actions"]==3
assert Decimal(x["all_copy_naive_sum_usd"])==copied==54882000
assert Decimal(x["deduplicated_action_sum_usd"])==total==18294000
assert x["approval_to_obligation_calendar_days"]==[10]
assert x["crosses_50m"]=={"all_copy_naive":True,"deduplicated_actions":False}
assert x["admitted_final_net_declaration_labels"]==0
print("9 scanned forms, 3 unique amendment-00 entries, identical dates and amounts across copies.")
