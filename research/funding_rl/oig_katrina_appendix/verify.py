"""Cross-check independent indexed projections of one historical audit appendix.

Printed page and row locators are document identifiers, never finance IDs.
No historical funding data, network, PDF binaries or future outcomes are read.
"""
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP

FIELDS=("state","report_local_row","assignment_type","printed_date","agency_printed","index_line","printed_page")

def require(value, message):
    if not value:
        raise ValueError(message)

def load(path, scope, anchors):
    with path.open(newline="",encoding="utf-8") as f:
        rr=csv.DictReader(f)
        require(tuple(rr.fieldnames)==FIELDS,"Unexpected projection schema")
        output=[]; last=0; seen=set()
        for r in rr:
            require(None not in r and all(r.values()),"Truncated or widened projection")
            state, nr, kind, day, agency, loc, pg=(r[k] for k in FIELDS)
            loc,pg,nr=map(int,(loc,pg,nr))
            require(loc>last and anchors[0]<=loc<=anchors[1] and pg in scope["appendix_printed_pages"],"Source order/anchor outside Appendix L")
            last=loc
            require(state in scope["body_counts"] and kind in ("DFA","TA"),"Unknown state or assignment kind")
            start=scope["body_counts"][state]["state_request_period_start"]
            require(start<=date.fromisoformat(day).isoformat()<=scope["appendix_period_through"],"Printed date outside scoped state table")
            key=(state,kind,nr)
            require(nr>0 and key not in seen,"Repeated report-row key")
            seen.add(key)
            output.append((state,kind,nr,day,agency,pg))
    return output

def main():
    d=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
    s=json.loads((d/"scope.json").read_text())
    a=load(d/"OIG_INDEX.csv",s,(8312,8515))
    b=load(d/"MIRROR_INDEX.csv",s,(3501,3828))
    require(a==b,"The representations disagree")
    types=Counter((state,kind) for state,kind,*_ in a)
    for state,kinds in s["expected_type_totals"].items():
        for kind,count in kinds.items():
            require(types[state,kind]==count,"Assignment count differs")
            seq=[n for st,k,n,*_ in a if st==state and k==kind]
            require(seq==list(range(1,count+1)),"Report numbering interrupted")
    dups=defaultdict(list)
    for st,k,n,day,ag,pg in a: dups[(st,k,day,ag)].append(n)
    multi={k:v for k,v in dups.items() if len(v)>1}
    body=s["body_counts"]
    for state,counts in body.items():
        require(counts["state_request"]+counts["federal_operation"]==counts["total"],"Body counts do not partition")
        require(sum(types[state,t] for t in ("DFA","TA"))==counts["state_request"],"State subset does not reconcile")
    def pct(v,n):
        return int((Decimal(100)*v/n).quantize(Decimal("1"),rounding=ROUND_HALF_UP))
    require([(pct(c["federal_operation"],c["total"]),pct(c["state_request"],c["total"])) for c in body.values()]==[(70,30),(81,19),(87,13)],"Printed body percentages differ")
    overall=sum(v["total"] for v in body.values())
    fed=sum(v["federal_operation"] for v in body.values())
    require((overall,fed,len(a))==(438,341,97),"Wrong scope totals")
    permit=all(s["historical_outcome_admission"][x] for x in (
        "authoritative_declaration_id_exposed","persistent_mission_identifier_exposed","signed_posting_delta_exposed",
        "finance_vintage_exposed","complete_amendment_and_deobligation_history_exposed"))
    require(not permit,"Do not promote these metadata to outcomes")
    out={
        "admitted_funding_labels":0,
        "checked_appendix_rows":len(a),
        "columns_agree_in_two_indexes_including_printed_page":6,
        "state_request_rows_in_body":sum(v["state_request"] for v in body.values()),
        "federal_operation_count_in_body":fed,"body_total":overall,
        "state_type_counts":s["expected_type_totals"],
        "rows_by_printed_page":dict(sorted(Counter(x[-1] for x in a).items())),
        "distinct_state_type_date_agency_keys":len(dups),
        "ambiguous_join_keys":len(multi),
        "rows_with_ambiguous_join_key":sum(map(len,multi.values())),
        "rows_lost_under_metadata_deduplication":len(a)-len(dups),
        "largest_collision":{"key":list(max(multi,key=lambda k:len(multi[k]))),"row_numbers":multi[max(multi,key=lambda k:len(multi[k]))]},
        "independent_disaster_episodes":1,
        "source_mode":s["source_mode"]
    }
    print(json.dumps(out,sort_keys=True,indent=2))

if __name__=="__main__":
    main()
