"""Bounded RQ4 evidence gate; the fixtures are not a real operational ledger."""
import csv
from datetime import date
from hashlib import md5, sha256
from html import unescape
import json
from pathlib import Path
import re
from subprocess import check_output
import sys

def tables():
    with Path("TABLE3.tsv").open() as f:
        rows=list(csv.DictReader(f,delimiter="\t"))
    fields=("allocation_no_request","administrative_request","political_request")
    out={}
    for r in rows:
        n=[int(r[k]) for k in fields]
        if sum(n)!=int(r["reported_total"]) or r["county"] in out:
            raise ValueError("Invalid Table 3 copy")
        out[r["county"]]=n
    totals=list(map(sum,zip(*out.values())))
    if (len(out),totals,out.get("Kisumu"),out.get("Tana River"))!=(6,[127,11,27],[20,2,16],[33,0,1]):
        raise ValueError("Table 3 unexpected")
    return {"counts":out,"row_sums":[*totals,sum(totals)],
            "as_printed":[126,11,28,165],"row_sums_minus_printed":[1,0,-1,0]}

def classify(r):
    k=r["kind"]
    result=dict(synthetic=r["synthetic"],stage=None,verified_recipient_receipt=False,verified_decision_receipt=False)
    if k=="allocation":
        result["stage"]="allocation_only"
    elif k=="waybill":
        result["stage"]="county_receipt_only" if r["dual_signed"] and r["matched_key"] else "unconfirmed_handoff"
    elif k=="distribution_return":
        if r["matched_key"]: raise ValueError("A matched return needs a separately specified validation contract")
        result["stage"]="unlinked_distribution_return"
    elif k=="partner_batch":
        issue, cutoff, event=map(date.fromisoformat,(r["document_day"],r["cutoff"],r["event_through"]))
        if issue<event: raise ValueError("publication predates stated completion")
        if cutoff<=issue:
            result["stage"]="exclude_later_or_same_day_document"
        else:
            result.update(stage="partner_reported_batch_distribution",quantity=r["quantity"],unit=r["unit"],
                          destinations_reported=r["destinations_reported"],scope=r["scope"])
    elif k in {"other_consignment","road_condition"}:
        result["stage"]="not_joined_to_filter_batch"
    elif k=="reach_estimates":
        if len(set(r["claims"]))==1: raise ValueError("No adjudication of reach defined")
        result["stage"]="reach_unresolved"
    else: raise ValueError("Unknown evidence kind")
    return result

def archive_check(root):
    with Path("SOURCES.tsv").open() as f:
        source=list(csv.DictReader(f,delimiter="\t"))
    for r in source:
        if r["artifact"]!="-":
            b=(root/r["artifact"]).read_bytes()
            assert sha256(b).hexdigest()==r["sha256"]
            if r["id"]=="AUDIT":
                assert len(b)==77366515 and md5(b).hexdigest()=="0436c102f003a5cc52a2056e9994e9b5"
    a=check_output(["pdftotext","-f","48","-l","51","-layout",str(root/"parliament-audit.pdf"),"-"]).decode()
    rows=tables()["counts"]
    for county,values in rows.items():
        pattern=r"(?m)\b"+re.escape(county)+r"\s+"+r"\s+".join(str(v) for v in [*values,sum(values)])+r"\s*$"
        assert re.search(pattern,a),county
    for pattern in (r"4\.25",r"sign a waybill",r"4\.26",r"not provide the audit team with waybill",
                    r"not easy to link",r"4\.29"):
        assert re.search(pattern,a,re.I),pattern
    shelters=check_output(["pdftotext","-f","45","-l","46","-layout",str(root/"parliament-audit.pdf"),"-"]).decode()
    assert "Kamagaga" in shelters and "Ombaka" in shelters and "February, 2022" in shelters
    def html(name):
        return " ".join(unescape(re.sub(r"<[^>]*>"," ",(root/name).read_text())).split())
    i=html("iom.html"); d=html("dhl.html")
    for token in ("1 December 2024","15 destinations","Garsen South","Garsen West","6,000 people"):
        assert token in i
    assert "25,000 people" in d
    joint=check_output(["pdftotext","-f","3","-l","3",str(root/"joint.pdf"),"-"]).decode()
    assert "1,000 water filters" in joint and "6,000 people" in joint
    return "five direct artifacts checked; source table and publication evidence cross-checked"

if __name__=="__main__":
    if len(sys.argv)>1:
        print(archive_check(Path(sys.argv[1])))
    cases=json.loads(Path("CASES.json").read_text())
    out={k:classify(v) for k,v in cases.items()}
    limits=["allocation_only","county_receipt_only","unconfirmed_handoff","unlinked_distribution_return",
            "partner_reported_batch_distribution","exclude_later_or_same_day_document","exclude_later_or_same_day_document",
            "not_joined_to_filter_batch","not_joined_to_filter_batch","reach_unresolved"]
    assert [r["stage"] for r in out.values()]==limits
    assert all(not r["verified_recipient_receipt"] and not r["verified_decision_receipt"] for r in out.values())
    assert [k for k,v in out.items() if "quantity" in v]==["dated_garsen"]
    print(json.dumps({"audit_samples":tables(),"cases":out},sort_keys=True,indent=2))
