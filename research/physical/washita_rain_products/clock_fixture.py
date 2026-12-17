"""Fictional rain-format guards, not a parser for unseen provider files."""
from datetime import datetime,timedelta,timezone
from decimal import Decimal
from dataclasses import dataclass,replace
CST=timezone(timedelta(hours=-6))
UTC=timezone.utc
@dataclass(frozen=True)
class Entry:
    t:str
    rain:str
    format:str
    station:str="FICT"
    qc:str="g"
    service:int=0
    cycle:str|None=None

def stamp(e):
    dt=datetime.fromisoformat(e.t)
    if dt.tzinfo is not None or dt.minute%5 or dt.second or dt.microsecond:
        raise ValueError("expected documented fixed CST clock and five-minute grid")
    return dt.replace(tzinfo=CST).astimezone(UTC)

def increment(current,previous=None):
    if current.format not in ("interval","cumulative"):
        raise ValueError("unknown product")
    a=stamp(current)
    def rain(e):
        v=Decimal(e.rain)
        if e.qc!="g" or e.service or not v.is_finite() or v<0:
            raise ValueError("bad data are not zero")
        return v
    cur=rain(current)
    if current.format=="interval":
        return cur
    if previous is None or current.station!=previous.station or previous.format!=current.format:
        raise ValueError("same series required")
    b=stamp(previous)
    if a-b!=timedelta(minutes=5):
        raise ValueError("cannot allocate a gap to one bin")
    if a.date()!=b.date(): 
        raise ValueError("reset edge not authenticated")
    if current.cycle is None or current.cycle!=previous.cycle:
        raise ValueError("same authenticated accumulation cycle required")
    base=rain(previous)
    if cur<base:
        raise ValueError("unexplained decrease")
    return cur-base

base=Entry("2003-07-01T17:45","1.00","cumulative",cycle="fictional-utc-day-start")
cur=replace(base,t="2003-07-01T17:50",rain="1.25")
assert stamp(cur).isoformat()=="2003-07-01T23:50:00+00:00"
assert increment(cur,base)==increment(replace(cur,format="interval",rain="0.25"))==Decimal(".25")
assert increment(replace(cur,rain="1.00"),base)==0
assert increment(replace(cur,format="interval",rain="0"))==0
assert cur.t.endswith("17:50") and stamp(cur).hour==23
tests=[
("UTC reset edge",replace(cur,t="2003-07-01T18:00"),replace(base,t="2003-07-01T17:55")),
("short-gap disaggregation",replace(cur,t="2003-07-01T17:55"),base),
("unknown cycle",replace(cur,cycle=None),base),
("moved station",replace(cur,station="NEW"),base),
("negative delta",replace(cur,rain="0.75"),base),
("missing endpoint",replace(cur,qc="M"),base),
("servicing at prior endpoint",cur,replace(base,service=1)),
("wrong product semantics",cur,replace(base,format="interval")),
("accidental DST offset",replace(cur,t=cur.t+"-05:00"),base),
("untyped file",replace(cur,format="unknown"),base),
("sentinel precipitation",replace(cur,rain="-999"),base),
]
for name,a,b in tests:
    try: increment(a,b)
    except ValueError as e: print(f"Rejected {name}: {e}")
    else: raise AssertionError(name)
print("Equivalent interval/counter deltas and observed zeros accepted; 11 ambiguous or faulty inputs rejected.")
