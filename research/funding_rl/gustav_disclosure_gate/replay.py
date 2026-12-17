"""Data-free identifiability check. All ledgers here are invented."""
from bisect import bisect_right
from datetime import date
from itertools import product
import json
limits=(100_000,1_000_000,50_000_000,200_000_000,500_000_000)
# Partial view: one disclosed issue and its later known reductions.
# Omitted actions are exactly $1m each in this intentionally idealized channel.
cases=[]
for published in (1_200_000,49_000_000,199_000_000,499_000_000):
    for reductions in (0,200_000,published):
        band_set=set()
        for n in range(501):
            total=published-reductions+1_000_000*n
            band_set.add(1+bisect_right(limits,total))
        cases.append([published,reductions,sorted(band_set)])
out={
 "fixture_ledgers":len(cases)*501,
 "cases":cases,
 "nominal_effective_to_register_days":{
     k:(date(2008,9,17)-d).days for k,d in
     (("LA_EM_3289",date(2008,8,29)),("AL_EM_3292",date(2008,8,30)),("LA_DR_1786",date(2008,9,2)))},
 "witnesses":{
    "cancellation_breaks_issue_sum_lower_bound":[1_200_000,0],
    "one_hidden_item_changes_band_at":[50_000_000,200_000_000,500_000_000]
 }
}
print(json.dumps(out,sort_keys=True,separators=(',',':')))
