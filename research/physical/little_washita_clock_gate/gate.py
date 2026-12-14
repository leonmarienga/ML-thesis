"""Fail-closed metadata admission utilities; tests below contain no field records."""
from dataclasses import dataclass
from datetime import datetime,timedelta,timezone
from decimal import Decimal

UTC=timezone.utc
CST=timezone(timedelta(hours=-6))
STEP=timedelta(minutes=5)
ZERO=timedelta(0)

@dataclass(frozen=True)
class Obs:
    station:str
    epoch:str
    time:datetime
    total:Decimal
    quality:str="g"
    service:bool=False

def time_cst(date,clock):
    return datetime.strptime(date+" "+clock,"%Y-%m-%d %H:%M").replace(tzinfo=CST).astimezone(UTC)

def increment(prev,after,convention=None):
    if not all(v.time.utcoffset()==ZERO for v in (prev,after)):
        return None,"unnormalized_clock"
    if (prev.station,prev.epoch)!=(after.station,after.epoch):
        return None,"different_sensor_epoch"
    if after.time-prev.time!=STEP:
        return None,"not_consecutive"
    if not all(v.quality=="g" and not v.service and v.total.is_finite() and v.total>=0 for v in (prev,after)):
        return None,"quality_or_service"
    assert convention in (None,"witnessed_utc_reset_retains_prior_total_at_0000")
    def at_boundary(v,zone):
        d=v.time.astimezone(zone)
        return d.hour==d.minute==d.second==0
    if convention is None and any(at_boundary(v,z) for v in (prev,after) for z in (UTC,CST)):
        return None,"reset_not_witnessed"
    # The choice is local to an exact station/product epoch backed by real
    # rows. No admission actually sets it in this documentary study.
    if convention is not None and at_boundary(prev,UTC):
        return after.total,"verified_counter_restart"
    if after.total<prev.total:return None,"unexplained_decrease"
    return after.total-prev.total,"consecutive_difference"

def candidate_row(station,code,units,approval,qualified):
    if (station,code,units)!=("USGS-07327550","00060","ft3/s"):
        return False,"wrong_outlet_or_measure"
    if approval!="approved" or not qualified:return False,"discharge_quality"
    return True,"descriptor_matches_only"

def visible_at(observed,received,cutoff):
    if received is None:return False
    if any(x.utcoffset()!=ZERO for x in (observed,received,cutoff)):return False
    return observed<=received<=cutoff
