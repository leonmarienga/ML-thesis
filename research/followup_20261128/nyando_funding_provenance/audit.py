"""Small provenance gate, not a funding or delivery estimator."""
from datetime import date,datetime
from pathlib import Path
import json,sys
from collections import defaultdict

def public_known(r,cutoff):
    d=r.get("public_at")
    if d is None:
        return False
    time=datetime.fromisoformat(d)
    if time.tzinfo is None or cutoff.tzinfo is None:
        raise ValueError("an exact offset-aware receipt/public timestamp is required")
    issue=r.get("document_date")
    if issue and time.date()<date.fromisoformat(issue):
        raise ValueError("availability timestamp predates the dated decision")
    return time<=cutoff

def fund_groups(records):
    out=defaultdict(list)
    for r in records:
        if r["kind"]=="fund_decision":out[r["scope"]].append(r["id"])
    return {k:sorted(v) for k,v in out.items()}

def sum_amounts(records):
    if not records:
        raise ValueError("unknown, not zero")
    if len({r["id"] for r in records})!=len(records):
        raise ValueError("duplicate source record")
    if len({(r["currency"],r["scope"],r["kind"]) for r in records})!=1:
        raise ValueError("currency, scope and measure must match")
    return sum(r["amount"] for r in records)

def typed_local_total(records,field,scope):
    picks=[r for r in records if r["kind"]==field and r["scope"]==scope]
    if len(picks)>1:
        raise ValueError("local counting requires person or shipment deduplication")
    return picks[0]["count"] if picks else None

if __name__=="__main__":
    rows=json.loads(Path(sys.argv[1]).read_text())
    assert len(rows)==len({r["id"] for r in rows})==15
    raw={r["id"]:r for r in rows}
    before=datetime.fromisoformat("2026-03-18T23:59:59+03:00")
    after=datetime.fromisoformat("2026-12-06T23:59:59+03:00")
    assert not any(public_known(r,c) for r in rows for c in (before,after))
    assert set(next(iter(fund_groups(rows).values())))=={"derf-ias","derf-children","derf-dpa"}
    assert len(fund_groups(rows))==1
    assert all("amount" not in r for r in rows if r["kind"]=="fund_decision")
    assert raw["ifrc-allocation"]["amount"]-raw["ifrc-expenditure"]["amount"]==raw["ifrc-closing"]["amount"]
    assert raw["ifrc-budget-category-total"]["amount"]-raw["ifrc-expenditure"]["amount"]==raw["ifrc-planning-variance"]["amount"]
    assert raw["ifrc-planning-variance"]["amount"]-raw["ifrc-closing"]["amount"]==1
    assert raw["ifrc-kisumu-feedback"]["unit"]=="feedback cases"
    assert sum_amounts([raw["derf-kadibo-2024"]])==700000
    for members in [[],[raw["eu-kenya"],raw["ifrc-allocation"]],[raw["ifrc-allocation"],raw["ifrc-expenditure"]],[raw["ifrc-allocation"]]*2]:
        try:
            sum_amounts(members)
        except ValueError:
            pass
        else:
            raise AssertionError("invalid accounting aggregation")
    for k in ("measured_unmet_need","realized_recipient_delivery","verified_local_transfer","road_passability"):
        assert typed_local_total(rows,k,"Ahero") is None
    try:
        public_known(dict(raw["derf-ias"],public_at="2026-03-17T12:00:00+03:00"),after)
    except ValueError: pass
    else: raise AssertionError("predated decision promoted to public availability")
    print("PASS: 3 alerts retained in 1 fund-defined crisis group; no decision-time public admissions.")
    print("PASS: allocation and budget-category calculations reconcile separately; cross-measure, cross-scope/currency and duplicate sums refused.")
    print("PASS: county feedback is not recipient delivery; Ahero demand, delivery, transfer and passability remain unknown.")
