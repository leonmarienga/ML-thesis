"""Score a pinned receipt-clock fixture export offline, without HTML or stored outcomes."""
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from sys import argv

SOURCE="54abb5d3a8719512cff90ee6303a0a01426ad670"
SCOPE="Fictional finite scenario; not operational guidance or field evidence."
FIXTURE_DIGEST="adb0e4da620e2241c1356106f7719317b87c41f930e9fa83555edd544b859b46"
def canonical(x):
    return json.dumps(x,sort_keys=True,separators=(",",":"),allow_nan=False).encode()

def simulate(m,ab,det,delay,message,rule):
    msg,issued,received=message
    base=m["travel_ticks"]
    dwell=m["unload_or_turnaround_ticks"]
    decision=base["DA"]+delay+dwell
    visible=received is not None and received<=decision
    trigger=msg=="closed" and ((rule=="receipt" and visible) or
                              (rule=="issue_diagnostic" and issued<=decision))
    route="detour" if rule=="detour" or trigger else "direct"
    blocked=set()
    if ab:blocked.add("AB")
    if det=="AD_blocked":blocked.add("AD")
    travel={**base,"DA":base["DA"]+delay,"DB":base["DB"]+(det=="DB_plus1")}
    sites=m["site_order"]
    delivered=dict.fromkeys(sites,0); late=delivered.copy()
    paths=[m["paths"][route],m["paths"]["truck2"]]
    drive=0; statuses=[]; leg_rows=[]
    for path,manifest in zip(paths,m["truck_load"],strict=True):
        t=0; legs=[]; status=None
        for j,(a,b) in enumerate(zip(path,path[1:])):
            e=a+b
            if e in blocked and t>=m["blocked_from_tick"]:
                legs.append([e,t,None,None,0,0]); status="interrupted"; break
            arrive=t+travel[e]; drive+=travel[e]
            end=arrive+(dwell if j!=len(path)-2 else 0)
            cargo=manifest.get(b,0); timely=0; delayed=0
            if cargo and end<=m["deadlines"][b]:delivered[b]+=cargo; timely=cargo
            elif cargo:late[b]+=cargo; delayed=cargo
            legs.append([e,t,arrive,end,timely,delayed]); t=end
        leg_rows.append(legs)
        statuses.append(status or ("returned" if t<=m["return_deadline"] else "late_return"))
    coverage=min(Fraction(delivered[s],m["demand"][s]) for s in sites)
    assert (4*coverage).denominator==1
    return dict(ab_blocked=ab,detour=det,da_plus=delay,report=message,cutoff=decision,
                visible=visible,rule=rule,route=route,delivered=[delivered[s] for s in sites],
                late=[late[s] for s in sites],total=sum(delivered.values()),min4=int(4*coverage),
                drive=drive,status=statuses,legs=leg_rows)

def require(ok,note):
    if not ok: raise ValueError(note)

def verify(doc):
    require(set(doc) == {"schema","scope","source_commit","case_number","admissible_report_at_decision","diagnostic_rule_not_admissible","site_order","rows","model","model_sha256"},"wrong envelope")
    require(doc["schema"]=="rq4-receipt-clock-replay-v2" and doc["scope"]==SCOPE and doc["source_commit"]==SOURCE,"wrong schema, scope or source")
    require(doc["diagnostic_rule_not_admissible"]=="issue_diagnostic","missing diagnostic boundary")
    m=doc["model"]
    require(doc["model_sha256"]==FIXTURE_DIGEST and sha256(canonical(m)).hexdigest()==FIXTURE_DIGEST,"fixture mismatch")
    n=doc["case_number"]
    require(type(n) is int and 1<=n<=60 and doc["site_order"]==m["site_order"],"wrong case or site ordering")
    q,mi=divmod(n-1,len(m["reports"]));q,di=divmod(q,len(m["initial_delays"]));ai,ti=divmod(q,len(m["detour_modes"]))
    expected=[simulate(m,bool(ai),m["detour_modes"][ti],m["initial_delays"][di],m["reports"][mi],r) for r in m["rules"]]
    case=expected[0]; msg=case["report"][0] if case["visible"] else None
    require(doc["admissible_report_at_decision"]==msg,"wrong report visibility")
    require(canonical(doc["rows"])==canonical(expected),"policy ledger differs from independent replay")
    return expected

if __name__=="__main__":
    doc=json.loads(Path(argv[1]).read_bytes())
    rows=verify(doc)
    print(f"Case {doc['case_number']}: four plans, leg clocks and score denominators recomputed.")
    for r in rows:print(r["rule"],"on-time",r["delivered"],"late",r["late"],"minimum",str(Fraction(r["min4"],4)))
