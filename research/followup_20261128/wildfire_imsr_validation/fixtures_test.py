import hashlib
from pathlib import Path
import re
from personnel import parse

D=Path(__file__).parent/"fixtures"
a=(D/"summer23.txt").read_text()
b=(D/"summer23_alt.txt").read_text()
c=(D/"winter21.txt").read_text()
m,x=parse(a,"2023-08-01")
assert parse(b,"2023-08-01")== (m,x)
assert m["nominal_utc"]=="2023-08-01T13:30Z"
assert [x[r] for r in ["ONCC","OSCC","SACC","NWCC"]]==[0,2595,128,3177]
assert m["national_reported"]==11009
m,y=parse(c,"2021-12-24")
assert m["nominal_utc"]=="" and m["issue_literal_utc"].endswith("13:30Z") and m["issue_boise_utc"].endswith("14:30Z")
assert y["SACC"]==49 and sum(y.values())==49
for changed,date,err in [
    (a,"2023-08-02","issue_date_mismatch"),
    (a.replace("           450          32","                        32",1),"2023-08-01","blank_or_invalid_personnel"),
    (a.replace("           450          32","           451          32",1),"2023-08-01","national_total_mismatch"),
    (a.replace("ONCC","OSCC",1),"2023-08-01","duplicate_row"),
    (a.replace("Active Incident Resource Summary","Incident Summary",1),"2023-08-01","table_header_unresolved"),
]:
    try: parse(changed,date)
    except ValueError as exc: assert str(exc)==err,(str(exc),err)
    else: raise AssertionError(err)
print("Eight fixture or altered-fixture checks passed.")
