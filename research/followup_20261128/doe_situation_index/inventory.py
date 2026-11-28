#!/usr/bin/env python3
"""Index-only DOE CESER archive audit. Uses lxml; never opens linked report bodies."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime,timedelta,timezone
from pathlib import Path
from urllib.parse import unquote,urljoin,urlsplit
from lxml.html import fromstring
from fetch import ROOT,HELENE,pattern

NUM=re.compile(r"(?:situation\s+(?:update|report)|\breport)\s*\x23?\s*(\d{1,2})(?![\d/])",re.I)
ANCHOR_LABEL=re.compile(r"(?:situation\s+(?:update|report)|combined\s+report|sit\s*rep)",re.I)
DATE=re.compile(r"\b(?:0?[1-9]|1[0-2])/(?:0?[1-9]|[12][0-9]|3[01])(?:/(?:20\d{2}|\d{2}))?\b")
URL_NUM=re.compile(r"(?:situation[ _-]+update[ _-]+(?:hurricane[ _-]+)?[a-z\s-]+[_-](\d{1,2})(?!\d)|(?:hurricane-ida-doe-situation-update-|joint-doe-situation-update-)(\d{1,2})(?!\d))",re.I)
ZONE={"EST":-5,"EDT":-4,"CST":-6,"CDT":-5,"UTC":0}
HOSTS={"energy.gov","www.energy.gov","doe.gov","www.doe.gov","cms.doe.gov","www.cms.doe.gov"}
def norm(s):
    return " ".join(s.split())
def utc_label(date,clock):
    m=re.fullmatch(r"(\d{1,2}:\d{2} [AP]M) ([A-Z]{3})",clock)
    if not m or m[2] not in ZONE:
        raise ValueError((date,clock))
    d=datetime.strptime(date,"%A, %B %d, %Y")
    if d.strftime("%A")!=date.split(",",1)[0]:
        return ""
    t=datetime.strptime(m[1],"%I:%M %p")
    return d.replace(hour=t.hour,minute=t.minute,tzinfo=timezone(timedelta(hours=ZONE[m[2]]))).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
def anchors(p,event,index_url):
    doc=fromstring(p.read_bytes())
    for a in doc.xpath("//main//a[@href]"):
        label=norm(a.text_content())
        h=urljoin(index_url,a.attrib["href"])
        u=urlsplit(h)
        if u.scheme!="https" or u.hostname not in HOSTS or not (u.path.lower().endswith(".pdf") or u.path.startswith(("/documents/","/ceser/articles/"))):
            continue
        if not ANCHOR_LABEL.search(label) or label.lower().startswith("learn more"):
            continue
        n=NUM.search(label)
        pth=unquote(u.path)
        m=URL_NUM.search(pth)
        if n:
            number=int(n[1]); number_source="indexed_label"
        elif m:
            number=int(m[1] or m[2]); number_source="url_only"
        else:
            number=None;number_source="unresolved"
        iss=""; date_label=""; clock_label=""; dt_conflict=False
        rows=a.xpath("ancestor::tr[1]")
        if rows:
            cells=[norm(x.text_content()) for x in rows[0].xpath("./td")]
            table=rows[0].xpath("ancestor::table[1]")[0]
            assert len(cells)==3 and all(v in norm(table.xpath(".//tr")[0].text_content()) for v in ("Date Issued","Time Issued"))
            date_label,clock_label=cells[1:]
            iss=utc_label(*cells[1:])
            dt_conflict=not iss
        else:
            wraps=a.xpath("ancestor::*[contains(concat(' ',normalize-space(@class),' '),' collection-item-wrapper ')][1]")
            summary=wraps[0].xpath("./*[contains(concat(' ',normalize-space(@class),' '),' collection-item__summary ')]") if wraps else []
            hay=label+" "+" ".join(norm(q.text_content()) for q in summary)
            date_label=";".join(sorted(set(DATE.findall(hay))))
        joined=bool(re.search(r"\bjoint\b|\bcombined\b|ida-and-nicholas|beta-sally-laura",label+" "+pth,re.I))
        yield dict(event=event,index_url=index_url,report_url=h,edition_number=number,
             edition_evidence=number_source,index_issue_utc=iss,index_date_label=date_label,index_clock_label=clock_label,
             clock_class="explicit_index_issue_clock" if iss else "weekday_date_conflict" if dt_conflict else "date_only" if date_label else "no_issue_clock",
             explicitly_joint_hint=int(joined))
def main():
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path); p.add_argument("output",type=Path)
    a=p.parse_args()
    events=sorted(set(re.findall(pattern,(a.source/"archive.html").read_text())))
    assert HELENE not in events
    series=defaultdict(list)
    page_counts={}
    for e in [*events,HELENE]:
        tag=e.split("/")[-1]
        selector=a.source/(tag+".html")
        assert selector.is_file()
        variants=[(selector,e)]
        for q in sorted(a.source.glob(tag+".listing*.html")):
            suffix=re.fullmatch(r".+\.listing(?:-(\d+))?\.html",q.name)
            assert suffix
            variants.append((q,"/ceser/listings/"+tag+(f"?page={suffix[1]}" if suffix[1] else "")))
        page_counts[tag]=len(variants)
        for q,page in variants:
            for r in anchors(q,tag,ROOT+page):
                series[tag].append(r)
        assert series[tag],tag
    totals=[]
    docs=defaultdict(set)
    out=[]
    for tag,rs in sorted(series.items()):
        grouped=defaultdict(list)
        for r in rs: grouped[r["report_url"]].append(r)
        for url,g in sorted(grouped.items()):
            fields=("edition_number","edition_evidence","clock_class","index_issue_utc","index_date_label","index_clock_label","explicitly_joint_hint")
            for key in fields:
                assert len({r[key] for r in g})==1,(url,key,g)
            out.append({**g[0],"indexes_seen":";".join(sorted(set(r["index_url"] for r in g)))})
            docs[url].add(tag)
        counts=Counter(g[0]["clock_class"] for g in grouped.values())
        first=sorted(g[0]["index_issue_utc"] for g in grouped.values() if g[0]["index_issue_utc"])
        editions=Counter(g[0]["edition_number"] for g in grouped.values() if g[0]["edition_number"] is not None)
        nc=Counter(g[0]["edition_evidence"] for g in grouped.values())
        totals.append(dict(event=tag,cohort="supplemental" if tag==HELENE.split("/")[-1] else "archive",
                   index_pages=page_counts[tag],unique_urls=len(grouped),
                   numbered_labels=nc["indexed_label"],numbered_url_only=nc["url_only"],unresolved_numbers=nc["unresolved"],
                   distinct_number_values=len(editions),numbers_with_multiple_urls=sum(c>1 for c in editions.values()),
                   explicit_index_issue_clocks=counts["explicit_index_issue_clock"],weekday_date_conflict=counts["weekday_date_conflict"],date_only=counts["date_only"],
                   no_index_issue_clock=counts["no_issue_clock"],first_index_issue_utc=first[0] if first else "",
                   last_index_issue_utc=first[-1] if first else ""))
    shared=[dict(report_url=k,series=len(v),events=";".join(sorted(v))) for k,v in sorted(docs.items()) if len(v)>1]
    a.output.mkdir(exist_ok=False)
    for file,rows in [("event-summary.csv",totals),("index-links.csv",out),("shared-across-event-pages.csv",shared)]:
        with (a.output/file).open("w",newline="") as f:
            w=csv.DictWriter(f,list(rows[0]),lineterminator="\n"); w.writeheader();w.writerows(rows)
    core=[r for r in totals if r["cohort"]=="archive"]
    s=dict(archive_event_pages=len(core),supplemental_event_pages=len(totals)-len(core),
           archive_event_url_rows=sum(r["unique_urls"] for r in core),distinct_link_urls=len(docs),archive_distinct_link_urls=len({r["report_url"] for r in out if r["event"]!=HELENE.split("/")[-1]}),
           shared_cross_event_urls=len(shared),explicit_archive_index_issue_clocks=sum(r["explicit_index_issue_clocks"] for r in core),
           archive_date_only=sum(r["date_only"] for r in core),archive_weekday_date_conflict=sum(r["weekday_date_conflict"] for r in core),archive_no_index_issue_clock=sum(r["no_index_issue_clock"] for r in core))
    (a.output/"summary.json").write_text(json.dumps(s,indent=2)+"\n")
    print(s)
if __name__=="__main__":main()
