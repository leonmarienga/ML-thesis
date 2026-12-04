"""Validate provenance and conservative date-level views; not an operational access estimate."""
from collections import Counter
from datetime import date
import csv
from gzip import decompress
from hashlib import sha256
from html import unescape
import io
import json
from pathlib import Path
import re

EVENT_FIELDS="id source document_date document_time scope asset stage status event_dates batch_id cargo_class lb_threshold".split()

def read(p,fields):
    t=csv.DictReader(io.StringIO(p.read_text()),delimiter="\t")
    if t.fieldnames!=fields:
        raise ValueError("Unexpected field schema")
    result=list(t)
    if any(None in r or None in r.values() for r in result):
        raise ValueError("Invalid row length")
    return result

def raw_sources():
    for key,want,anchors in [
        ("dot","321a7717bb4cf9bf3844f47f0a096d49091ebb2c8c7d66f0d8c443c529634d81",
         [r"9/18/22 9:00am",r"9/18/22 6:00pm",r"Hooper Bay:[^.]*debris",r"Chevak:[^.]*road",
          r"Scammon Bay: .*partially underwater",r"old Golovin Airport[^.]*water",r"runway[^.]*usable",
          r"boat harbor[^.]*water",r"roads[^.]*compromised"]),
        ("army","ae697597f45b2350cb385a67a9e99dea72d14151e3608e6a1f7832099e6f5ece",
         [r"Bethel and Nome Sept. 21",r"mission sustainment supplies",
          r"Golovin[^.]*Hooper Bay"]),
    ]:
        raw=decompress(Path(key+".html.gz").read_bytes())
        if sha256(raw).hexdigest()!=want:
            raise ValueError("Archive source mismatch: "+key)
        text=" ".join(unescape(re.sub(r"<[^>]*>"," ",raw.decode())).split())
        for phrase in anchors:
            if re.search(phrase,text,re.I) is None:
                raise ValueError("Missing archive anchor in "+key)
    return 2

def assess(sources,rows):
    keys={s["source"] for s in sources}
    if keys!={"DOT","GOV","ARMY","AF"}:
        raise ValueError("Lost source identity")
    if len(rows)!=16 or len({r["id"] for r in rows})!=16:
        raise ValueError("Observation roster changed")
    for r in rows:
        if r["source"] not in keys or not r["document_date"].startswith("2022-"):
            raise ValueError("Source or date outside Merbok fixture")
        if r["status"] in {"VERIFIED_FULFILLMENT","OPEN_ALL_MODES","CLOSED_ALL_MODES"}:
            raise ValueError("Unsupported operational state")
        if r["status"]=="REPORTED_USABLE" and r["asset"]!="runway":
            raise ValueError("Runway status cannot flow to another asset")
        if r["source"]=="DOT" and r["document_date"]!="2022-09-18":
            raise ValueError("Out-of-scope DOT vintage")
        if r["lb_threshold"] and (r["stage"],r["id"],r["batch_id"],r["lb_threshold"])!=(
             "hub","F01","seoc-29-30",">14000"):
            raise ValueError("Unverified cargo reallocation")
        if r["id"]=="D05" and r["asset"]!="old airport only":
            raise ValueError("Old and current airports not interchangeable")
    groups={r["id"]:r for r in rows}
    for a in ("A01","G03","F01"):
        if groups[a]["batch_id"] in {groups[b]["batch_id"] for b in ("A01","G03","F01") if b!=a}:
            raise ValueError("Distinct source/operations inappropriately joined")
    if groups["F02"]["batch_id"]!=groups["F01"]["batch_id"] or groups["F02"]["status"]!="PLANNED":
        raise ValueError("Onward plan changed to result")
    views={}
    for cutoff in ("2022-09-18","2022-09-19","2022-09-23","2022-10-01","2022-10-06"):
        # Strict date-only documentary filter; time on page is not verified receipt.
        admitted=[r for r in rows if date.fromisoformat(r["document_date"])<date.fromisoformat(cutoff)]
        views[cutoff]=dict(records=len(admitted),stages=dict(Counter(r["stage"] for r in admitted)),
                           hub_lb_thresholds=[r["lb_threshold"] for r in admitted if r["lb_threshold"]],
                           recipient_fulfillment_verified=False)
    return views

if __name__=="__main__":
    sources=read(Path("SOURCES.tsv"),"source capture date label url".split())
    rows=read(Path("EVENTS.tsv"),EVENT_FIELDS)
    result=assess(sources,rows)
    for key,field,value in (
      ("D06","asset","road to village"), ("F01","stage","community"),
      ("G03","batch_id","seoc-29-30"), ("F02","status","VERIFIED_FULFILLMENT"),
      ("D05","asset","current airport")
    ):
        changed=[dict(r) for r in rows]
        next(r for r in changed if r["id"]==key)[field]=value
        try: assess(sources,changed)
        except ValueError: pass
        else: raise AssertionError("Improperly admitted "+key)
    print(json.dumps(dict(direct_sources_checked=raw_sources(),date_views=result,
                          unsupported_substitution_checks_rejected=5),indent=2,sort_keys=True))
