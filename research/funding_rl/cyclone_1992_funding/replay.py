"""Replay the documented ineligible cost categories and dated candidate keys."""
from datetime import date,timedelta
from hashlib import sha256
from pathlib import Path
import csv,re,sys

for line in Path("EXTRACT_SHA256SUMS").read_text().splitlines():
    h,p=line.split("  ",1)
    assert sha256(Path(p).read_bytes()).hexdigest()==h,p
def read(f): return " ".join(Path("extracts/"+f+".txt").read_text().split())
g=read("nsiad-93-180")
dod=tuple(map(lambda x:int(x.replace(",","")),re.search(
    r"Totals \$([\d,]+) \$([\d,]+) \$([\d,]+) \$([\d,]+) \$([\d,]+)",g).groups()))
corps=tuple(map(lambda x:int(x.replace(",","")),re.search(
    r"\$([\d,]+) \$([\d,]+) \$([\d,]+) \$([\d,]+) \$441,263",g).groups()))+(441263,)
assert sum(dod[:-1])==dod[-1] and sum(corps[:-1])==corps[-1]
assert (dod[-1],corps[-1])==(117631,441263)
assert "reimbursed DOD $137 million" in read("nsiad-94-41")
assert re.search(r"75 percent .*?up to \$10.*?95 percent of total eligible costs",read("loc-188"))
for f in ("loc-184","loc-198"):
    assert re.search(r"100 percent of eligible public assistance costs exceeding \$10 per capita",read(f),re.I)
assert "Box 14" in read("rg412-finding") and "Mission assignments" in read("rg412-finding")
assert all(x in read("rg412-series") for x in ("2328719","2328805","2328832"))
assert "Flood Cleanup Subject Files" in read("rg412-interruption") and "August 15, 2016" in read("rg412-interruption")
keys=[("DR955-FL","andrew",date(1992,8,24)),("DR956-LA","andrew",date(1992,8,26)),
      ("DR961-HI","iniki",date(1992,9,12)),("DR957-GU","omar",date(1992,8,28))]
w=csv.writer(sys.stdout,lineterminator="\n")
w.writerow(("declaration","episode","date","horizon_36mo","mature_at_plus_90d","dod_est_cost_1000usd","corps_est_cost_1000usd","sum_est_cost_1000usd","eligible_signed_target"))
for (dr,ep,day),a,b in zip(keys,dod,corps):
    end=day.replace(year=day.year+3)
    w.writerow((dr,ep,day,end,end+timedelta(days=90),a,b,a+b,"no"))
