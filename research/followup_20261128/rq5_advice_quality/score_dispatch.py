"""Candidate RQ5 single-dispatch scoring contract. No enrollment or live dispatch."""
from dataclasses import dataclass
from fractions import Fraction
import json
import sys

SCALE = 10_000
UNSCORED = frozenset(("missing", "timed_out", "withdrawn"))

def integer(value):
    return type(value) is int and value >= 0

def vector(value, size, check=integer):
    return type(value) is list and len(value)==size and all(check(v) for v in value)

def matrix(value, rows, cols, check=integer):
    return vector(value, rows, lambda row: vector(row, cols, check))

def require(ok, field):
    if not ok:
        raise ValueError(f"invalid case: {field}")

@dataclass(frozen=True)
class Case:
    need: tuple
    stock: tuple
    route: tuple
    handling: int
    cargo: tuple
    volume: tuple
    weight: tuple
    arrival_bp: tuple

    @classmethod
    def from_dict(cls, d):
        names={"need","stock","route","handling","cargo","volume","weight","arrival_bp"}
        require(type(d) is dict and set(d)==names, "fields")
        require(type(d["stock"]) is list and bool(d["stock"]), "stock dimensions")
        require(type(d["route"]) is list and bool(d["route"]), "route dimensions")
        r,c=len(d["stock"]),len(d["route"])
        for name,n in (("stock",r),("route",c)):
            require(vector(d[name],n),name)
        for name in ("cargo","volume","weight"):
            require(vector(d[name],r,lambda v: integer(v) and v>0),name)
        require(integer(d["handling"]),"handling")
        require(matrix(d["need"],r,c),"need")
        require(any(map(any,d["need"])),"positive demand required")
        require(matrix(d["arrival_bp"],r,c,lambda v: integer(v) and v<=SCALE),"arrival_bp")
        return cls(tuple(map(tuple,d["need"])),tuple(d["stock"]),tuple(d["route"]),d["handling"],
                   tuple(d["cargo"]),tuple(d["volume"]),tuple(d["weight"]),tuple(map(tuple,d["arrival_bp"])))

def result(status, feasible, primary, reasons=(), delivered=None):
    return dict(status=status,feasible=feasible,
                primary=None if primary is None else [primary.numerator,primary.denominator],
                reasons=list(reasons),
                weighted_delivered=None if delivered is None else [delivered.numerator,delivered.denominator])

def score(case, envelope):
    if type(envelope) is not dict or type(envelope.get("state")) is not str:
        raise ValueError("invalid submission envelope")
    state=envelope["state"]
    if state in UNSCORED:
        if set(envelope)!={"state"}:
            raise ValueError("unscored state cannot carry a plan")
        return result(state,None,None)
    if state!="submitted" or set(envelope)!={"state","shipments"}:
        raise ValueError("invalid submission envelope")
    q=envelope["shipments"]
    r,c=len(case.stock),len(case.route)
    if not matrix(q,r,c,lambda _: True):
        return result(state,False,Fraction(0),("shape",))
    if not matrix(q,r,c):
        return result(state,False,Fraction(0),("quantity",))
    arrivals=[[q[i][j]*case.arrival_bp[i][j] for j in range(c)] for i in range(r)]
    reasons=[]
    if any(sum(q[i])>case.stock[i] for i in range(r)):
        reasons.append("stock")
    if any(sum(case.cargo[i]*q[i][j] for i in range(r))>case.route[j] for j in range(c)):
        reasons.append("route")
    if sum(case.volume[i]*sum(q[i]) for i in range(r))>case.handling:
        reasons.append("handling")
    if any(arrivals[i][j]>SCALE*case.need[i][j] for i in range(r) for j in range(c)):
        reasons.append("oversupply")
    if reasons:
        return result(state,False,Fraction(0),reasons)
    ratios=[]
    total=0
    for j in range(c):
        demand=sum(case.weight[i]*case.need[i][j] for i in range(r))
        if demand:
            delivered=sum(case.weight[i]*arrivals[i][j] for i in range(r))
            total+=delivered
            ratios.append(Fraction(delivered,SCALE*demand))
    return result(state,True,min(ratios),delivered=Fraction(total,SCALE))

def from_json(stream):
    def constants(value):
        raise ValueError(f"nonfinite JSON number: {value}")
    def unique(items):
        d={}
        for k,v in items:
            if k in d:
                raise ValueError(f"duplicate JSON field: {k}")
            d[k]=v
        return d
    data=json.load(stream,parse_constant=constants,object_pairs_hook=unique)
    if type(data) is not dict or set(data)!={"case","submission"}:
        raise ValueError("expected case and submission")
    return score(Case.from_dict(data["case"]),data["submission"])

if __name__=="__main__":
    try:
        print(json.dumps(from_json(sys.stdin),sort_keys=True))
    except (ValueError, TypeError) as exc:
        print(str(exc),file=sys.stderr)
        sys.exit(2)
