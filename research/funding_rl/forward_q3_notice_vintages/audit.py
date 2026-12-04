"""Exact official notice scoping and date-only replay; no financial features."""
import csv, re, hashlib, sys
from datetime import datetime, date
from html import unescape
from pathlib import Path

p=Path(__file__).resolve().parent
TARGET={
"indiana_initial":"DR-4933-IN","indiana_close_sba":"DR-4933-IN","indiana_later_sba":"DR-4933-IN",
"nd_initial_sba":"DR-4934-ND","texas_initial":"DR-4935-TX","texas_close":"DR-4935-TX",
"colorado_initial":"DR-4944-CO"}
CUTOFFS=("2026-08-31","2026-09-11","2026-09-16","2026-09-30","2026-10-01")
D=r"[A-Z][a-z]+ \d{1,2}, 2026"

def ymd(s):
    return datetime.strptime(s,"%B %d, %Y").date().isoformat()

def inspect(text,target,docid):
    if f"[FR Doc No: {docid}]" not in text: raise ValueError("wrong numbered document")
    if "AGENCY: U.S. Small Business Administration." not in text: raise ValueError("wrong agency")
    expected=target.split("-")[1]
    text=re.sub(r"FEMA-\s*(\d+)-\s*DR",r"FEMA-\1-DR",text)
    header=text.split("SUMMARY:",1)[1].split("ADDRESSES:",1)[0]
    if not re.search(fr"\(FEMA-{expected}-DR\), dated {D}",header): raise ValueError("wrong scope")
    original=re.search(fr"\(FEMA-{expected}-DR\), dated ({D})",header)[1]
    issued=re.search(fr"DATES: Issued on ({D})",header)[1]
    incident=re.search(fr"Incident Period: ({D}) (and continuing|through ({D}))\.",header)
    if incident is None: raise ValueError("missing incident edition")
    return ymd(original),ymd(issued),ymd(incident[1]),ymd(incident[3]) if incident[3] else ""

def main(root):
    pin=(p/"PINNED_Q3.tsv").read_bytes()
    assert hashlib.sha1(f"blob {len(pin)}\0".encode()+pin).hexdigest()=="d1c95eee28fd492cf0f0bcd2921745af5416f2ad"
    q3={r["declaration"]:r for r in csv.DictReader(pin.decode().splitlines(),delimiter="\t")}
    digests=dict(reversed(z.split()) for z in (p/"CAPTURE_SHA256.txt").read_text().splitlines())
    refs=list(csv.DictReader((p/"SOURCES.tsv").open(),delimiter="\t"))
    ledger=[]; rejected=[]
    for d in refs:
        name,posted,doc_id=d["document"],d["window"],d["doc_id"]
        f=name+".html"; b=(root/f).read_bytes()
        if hashlib.sha256(b).hexdigest()!=digests[f]: raise ValueError("wrong source bytes")
        text=" ".join(unescape(re.sub("<[^>]+>"," ",b.decode())).split())
        if name not in TARGET:
            try:
                inspect(text,"DR-4935-TX",doc_id)
            except ValueError as e:
                rejected.append([name,str(e)])
            else:
                raise AssertionError("out-of-scope control admitted")
            continue
        target=TARGET[name]
        orig,issued,start,end=inspect(text,target,doc_id)
        assert orig==q3[target]["declared_utc_date"] and start==q3[target]["incident_begin_utc_date"]
        assert posted>=issued>=orig
        if end: assert end==q3[target]["incident_end_utc_date"]
        ledger.append([target, name, doc_id, orig,issued,posted,start,end,"CLOSED" if end else "CONTINUING"])
    w=csv.writer(sys.stdout,delimiter="\t",lineterminator="\n")
    if sys.argv[-1]=="--table":
        w.writerow("id source doc_id declaration_utc_date notice_issue_date archive_issue_date start end date_status".split())
        w.writerows(ledger)
    else:
        w.writerow("cutoff_exclusive id status documented_end current_registry_end_for_comparison_only".split())
        for c in CUTOFFS:
            for key in sorted(set(TARGET.values())):
                eligible=[x for x in ledger if x[0]==key and x[5]<c]
                z=max(eligible,key=lambda x:(x[5],x[4])) if eligible else None
                w.writerow([c,key,z[8] if z else "NO_PRIOR_ARCHIVE",z[7] if z else "",q3[key]["incident_end_utc_date"]])
    print(f"Accepted {len(ledger)} notices; controls rejected: {rejected}",file=sys.stderr)

if __name__=="__main__":
    main(Path(sys.argv[1]))
