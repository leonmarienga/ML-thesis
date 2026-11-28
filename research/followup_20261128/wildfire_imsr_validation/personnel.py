"""Extract date and Total Personnel from first-page Poppler layout text."""
from datetime import datetime, timedelta, timezone
import re
from zoneinfo import ZoneInfo

REGIONS = tuple("AICC EACC GBCC NRCC NWCC ONCC OSCC RMCC SACC SWCC".split())
TABLE = "Active Incident Resource Summary"
NUM = r"(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)"
ISSUE = re.compile(r"^\s*([A-Za-z]+), +([A-Za-z]+ [0-9]{1,2}, [0-9]{4})\s*[–—-]\s*([0-9]{4})\s+(MDT|MST)\s*$",re.M)

def fail(msg):
    raise ValueError(msg)

def parse(text, expected):
    text = text.split("\f")[0]
    lines=text.splitlines()
    matches=ISSUE.findall(text)
    if len(matches)!=1:
        fail("issue_header_unresolved")
    weekday,day,tm,tz=matches[0]
    local=datetime.strptime(day+" "+tm,"%B %d, %Y %H%M")
    if local.date().isoformat()!=expected or local.strftime("%A")!=weekday:
        fail("issue_date_mismatch")
    civil=local.replace(tzinfo=ZoneInfo("America/Boise"))
    literal=local.replace(tzinfo=timezone(timedelta(hours=-6 if tz=="MDT" else -7)))
    def utc(d):
        return d.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    meta={"report_date":expected,"printed_clock":tm+" "+tz,
          "issue_literal_utc":utc(literal),"issue_boise_utc":utc(civil),
          "nominal_utc":utc(literal) if civil.utcoffset()==literal.utcoffset() else "",
          "observation_time_utc":"","first_public_utc":""}
    found=[i for i,line in enumerate(lines) if line.strip()==TABLE]
    if len(found)!=1:
        fail("table_header_unresolved")
    opener=found[0]
    window=lines[opener+1:opener+7]
    hdr=[x for x in window if x.count("Personnel")==2]
    heli=[x for x in window if re.search(r"\bGACC\b.*\bHelicopters\b",x)]
    if len(hdr)!=1 or len(heli)!=1 or not any(re.search(r"\bTotal\s+Change in\b",x) for x in window):
        fail("table_column_headers_unresolved")
    center=lambda m:(m.start()+m.end())/2
    h=center(re.search("Helicopters",heli[0]))
    p,q=[center(m) for m in re.finditer("Personnel",hdr[0])]
    if not h<p<q:
        fail("table_column_geometry_unresolved")
    left,right=(h+p)/2,(p+q)/2
    result={}; table_total=None; started=False
    for line in lines[opener+1:]:
        fields=list(re.finditer(r"\S+",line))
        if not fields:
            continue
        label=fields[0].group()
        if label not in (*REGIONS,"Total"):
            if started:
                break
            continue
        started=True
        if label in result or (label=="Total" and table_total is not None):
            fail("duplicate_row")
        selected=[m.group() for m in fields[1:] if left<=center(m)<right]
        if len(selected)!=1 or not re.fullmatch(NUM,selected[0]):
            fail("blank_or_invalid_personnel")
        val=int(selected[0].replace(",",""))
        if label=="Total":
            table_total=val
            break
        result[label]=val
    if set(result)!=set(REGIONS):
        fail("regional_rows_incomplete")
    if table_total is not None and sum(result.values())!=table_total:
        fail("national_total_mismatch")
    meta["national_reported"]=table_total
    return meta,result
