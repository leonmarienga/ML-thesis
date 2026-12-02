from pathlib import Path
from datetime import datetime, timedelta, timezone
import hashlib, json, re

p=Path(__file__).resolve().parent
g=(p/"gauge.json").read_bytes()
assert hashlib.sha256(g).hexdigest()=="956a1ec19e79eb1bb170cf80d54a5504797acf04b6ed53ba2b3d3ba361d45798"
g=json.loads(g)
assert (g["lid"],g["name"],g["county"],g["state"]["abbreviation"],g["usgsId"])==(
    "ECHM2","Hudson Branch near Rogers Avenue at Ellicott City","Howard","MD","")
assert g["flood"]["stageUnits"]=="ft" and g["flood"]["categories"]["minor"]["stage"]==258
assert g["datums"]["vertical"]["value"]==[] and g["inundation"]["zeroDatum"] is None
c=g["flood"]["crests"]
numbers=sorted((r["occurredTime"],r["stage"],r["flow"],r["preliminary"],r["olddatum"]) for r in c["historic"])
assert numbers==[("2018-05-27T20:30:00Z",258.98,0,"O",False),("2018-05-27T21:55:00Z",261.06,0,"O",False)]
assert c["historic"]==list(reversed(c["recent"]))
local=timezone(timedelta(hours=-4))
values=[]
for row in re.findall(r"<tr>.*?</tr>",(p/"HUDSON_ROWS.html").read_text(),re.S):
    city,branch,gate,stage,local_time,note = re.findall(r"<td>(.*?)</td>",row,re.S)
    assert (city,branch,gate)==("Ellicott City, MD","Hudson Branch","258.0")
    assert ("first flood wave" if not values else "second flood wave") in note
    t=datetime.strptime("2018/"+local_time.upper(),"%Y/%m/%d %I:%M%p").replace(tzinfo=local)
    values.append((t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),float(stage)))
assert values==[x[:2] for x in numbers]
prose=datetime(2018,5,27,17,53,tzinfo=local)
stage_table=datetime.fromisoformat(values[-1][0].replace("Z","+00:00"))
assert stage_table-prose==timedelta(minutes=2)
print("Both named NWS stage rows match ECHM2 ledger; second crest is 2 min later than NWS event prose; datum unknown")
