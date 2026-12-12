"""Recompute exact printed arithmetic and verify observation-grain exclusions."""
from bisect import bisect_right
from datetime import date
import csv
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
def read(file):
    with (ROOT/file).open() as f:
        return list(csv.DictReader(f))

s=json.loads((ROOT/"SOURCES.json").read_text())
a=s["action"]
g=s["agency_snapshot"]
d=s["drf_snapshot"]
agency=read("CRS_T19.csv")
drf=read("DRF_APP_A.csv")
assert len(agency)==len({r["entity_key"] for r in agency})==29
asum=sum(int(r["net_obligation_usd"]) for r in agency)
assert asum==g["dollar_printed_total"]==441280673
assert next(int(r["net_obligation_usd"]) for r in agency if r["entity_key"]=="USFS")==g["dollar_usfs"]==18990000
assert len(drf)==len({r["declaration"] for r in drf})==6
rsum=sum(int(r["obligations_through_fy2019_musd"]) for r in drf)
projected=sum(int(r["combined_actual_and_projected_musd"]) for r in drf)
assert rsum==d["rounded_million_usd_total"]==4885
assert projected==d["rounded_million_usd_projected_total"]==4929
tx=next(r for r in drf if r["declaration"]=="1791")
assert tx["state"]=="TX" and tx["obligations_through_fy2019_musd"]=="4422"
assert a["dollar_estimate"]==a["dollar_this_action"]==a["dollar_cumulative"]==4000000
assert a["mission"]!=a["replaces"] and a["amendment"]=="00" and a["kind"]=="new_id_replacement"
assert not a["authenticated_signed_original"] and a["predecessor_delta"] is None and a["fiscal_closeout"] is None
assert s["subtask"]["signed_obligation"] is None and g["declaration_join"] is None and d["mission_assignment_breakout"] is None
auth,print_date,request=(date.fromisoformat(v[:10]) for v in (a["obligation_as_printed"],a["print_time_as_printed"],a["request_received_as_printed"]))
declaration=date.fromisoformat(s["declaration"]["effective"])
assert (auth-declaration).days==9 and (auth-request).days==1 and (print_date-auth).days==5
assert (declaration-date.fromisoformat(s["subtask"]["request_date_as_printed"])).days==3
bounds=(100000,1000000,50000000,200000000,500000000)
band=lambda x:bisect_right(bounds,x)+1
misuse=[band(x) for x in (a["dollar_this_action"],asum,int(tx["obligations_through_fy2019_musd"])*10**6)]
assert misuse==[3,5,6]
assert s["result"]==dict(admitted_target_rows=0,independent_episodes_with_admitted_targets=0)
print(json.dumps(dict(crs_amount_rows=len(agency),crs_net_snapshot_usd=asum,drf_drs=len(drf),
    drf_reported_through_fy2019_musd=rsum,drf_combined_actual_estimated_musd=projected,
    levels_if_misused=misuse,observed_episode_count=1,**s["result"]),sort_keys=True))
