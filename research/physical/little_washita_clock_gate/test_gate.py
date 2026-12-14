from dataclasses import replace
from datetime import timedelta
from decimal import Decimal
from gate import Obs,time_cst,increment,candidate_row,visible_at,STEP

def t(d,v):return time_cst("2023-07-"+d,v)
# All invented dates and values; these do not assert real observation timing.
a=Obs("A234","after_relocation",t("14","16:30"),Decimal("2.75"))
b=replace(a,time=a.time+STEP,total=Decimal("3.00"))
u=replace(a,time=t("14","18:00"),total=Decimal("9"))
c=replace(a,time=t("15","00:00"),total=Decimal("8"))
tests=[
 (str(t("14","16:30")),"2023-07-14 22:30:00+00:00"),
 (str(t("14","18:00")),"2023-07-15 00:00:00+00:00"),
 (increment(a,b),(Decimal(".25"),"consecutive_difference")),
 (increment(a,replace(b,station="A134")),(None,"different_sensor_epoch")),
 (increment(a,replace(b,epoch="new_sensor")),(None,"different_sensor_epoch")),
 (increment(a,replace(b,time=b.time+STEP)),(None,"not_consecutive")),
 (increment(a,replace(b,quality="M")),(None,"quality_or_service")),
 (increment(a,replace(b,service=True)),(None,"quality_or_service")),
 (increment(a,replace(b,total=Decimal("0"))),(None,"unexplained_decrease")),
 (increment(replace(u,time=u.time-STEP),u),(None,"reset_not_witnessed")),
 (increment(u,replace(u,time=u.time+STEP,total=Decimal(".2"))),(None,"reset_not_witnessed")),
 (increment(replace(c,time=c.time-STEP),c),(None,"reset_not_witnessed")),
 (increment(c,replace(c,time=c.time+STEP)),(None,"reset_not_witnessed")),
 (increment(u,replace(u,time=u.time+STEP,total=Decimal(".2")),"witnessed_utc_reset_retains_prior_total_at_0000"),(Decimal(".2"),"verified_counter_restart")),
 (candidate_row("USGS-07327500","00060","ft3/s","approved",True),(False,"wrong_outlet_or_measure")),
 (candidate_row("USGS-07327550","00065","ft3/s","approved",True),(False,"wrong_outlet_or_measure")),
 (candidate_row("USGS-07327550","00060","ft3/s","provisional",True),(False,"discharge_quality")),
 (candidate_row("USGS-07327550","00060","ft3/s","approved",True),(True,"descriptor_matches_only")),
 (visible_at(a.time,None,b.time),False),
 (visible_at(a.time,b.time+STEP,b.time),False),
 (visible_at(a.time,b.time,b.time),True)]
for i,(a,b) in enumerate(tests):assert a==b,(i,a,b)
print(f"{len(tests)} fictional time, quality, provenance and outlet checks passed.")
