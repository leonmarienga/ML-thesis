"""Inventory index links only, not report values or release timestamps."""
import collections
import csv
import datetime as dt
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit

YEAR_PAGE={2022:2,2024:1}
ORIGIN="https://www.nifc.gov"
BASE=ORIGIN+"/nicc/incident-information/imsr"
DAY=dt.timedelta(days=1)

class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls=set()

    def handle_starttag(self,t,a):
        if t=="a" and (value:=dict(a).get("href")):
            self.urls.add(urljoin(BASE,value))

def parse_date(address,y):
    url=urlsplit(address)
    if url.hostname!="www.nifc.gov" or url.scheme!="https":
        return None
    match=re.search(r"/IMSR/([0-9]{4})/([A-Za-z]+)/([^/]+)\.pdf\Z",unquote(url.path),re.I)
    if not match or int(match[1])!=y:
        return None
    name=match[3]
    m=re.fullmatch(r"([0-9]{8})IMSR(?:_[0-9]+)?",name,re.I)
    s=re.fullmatch(rf"IMSR_CY{y%100:02d}_([0-9]{{8}})(?:_[0-9]+)?",name,re.I)
    if m:
        parsed=dt.datetime.strptime(m[1],"%Y%m%d").date()
    elif s:
        parsed=dt.datetime.strptime(s[1],"%m%d%Y").date()
    else:
        return None
    if parsed.year!=y or parsed.strftime("%B").lower()!=match[2].lower():
        raise ValueError(f"Path and embedded date conflict: {address}")
    return parsed

def seed(location):
    rows=[]
    summaries=[]
    for year,page in YEAR_PAGE.items():
        data=(location/f"page-{page}.html").read_bytes()
        h=Anchors();h.feed(data.decode())
        bydate=collections.defaultdict(set)
        start=dt.date(year,7,30)
        end=dt.date(year,10,31)
        for address in h.urls:
            date=parse_date(address,year)
            if date is not None and start<=date<=end:
                bydate[date].add(address)
        targets=[start+DAY*i for i in range((end-start).days+1)]
        for d in targets:
            links=sorted(bydate[d])
            rows.append({"report_date":d.isoformat(),"candidate_count":len(links),"candidate_urls":";".join(links)})
        summaries.append({"season":year,"index_url":f"{BASE}?page={page}","index_sha256":hashlib.sha256(data).hexdigest(),
                         "date_grid":len(targets),"one_link_days":sum(len(bydate[d])==1 for d in targets),
                         "ambiguous_date_links":[d.isoformat() for d in targets if len(bydate[d])>1],
                         "no_index_link":[d.isoformat() for d in targets if not bydate[d]],
                         "maximum_target_days_for_matched_report_triple":sum(all(len(bydate[d-k*DAY])==1 for k in (0,1,2)) for d in targets[2:])})
    return rows,summaries

if __name__=="__main__":
    src,out=map(Path,sys.argv[1:])
    rows,summaries=seed(src)
    out.mkdir(exist_ok=True)
    with (out/"index-dates.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader();w.writerows(rows)
    (out/"index-summary.json").write_text(json.dumps(summaries,indent=2,sort_keys=True)+"\n",encoding="utf-8")
