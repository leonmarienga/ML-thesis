"""Reconcile one bounded historical metadata extract against its source feed."""
import argparse
import csv
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path
import re
import xml.etree.ElementTree as ET

B=Path(__file__).resolve().parent
anchor=datetime(2022,9,29,13,tzinfo=timezone.utc)  # illustrative: not actual declaration time
boot="351776b2a01fe4acfc418c8e314c6e21f09780cf"
def read():
    with (B/"CATALOG_20220929_20221029.csv").open(newline="") as f:
        return list(csv.DictReader(f))
def validate(rows):
    assert len(rows)==31
    seen=set()
    for j,r in enumerate(rows):
        expected=(anchor+timedelta(days=j)).date()
        entry=datetime.fromisoformat(r["entry_dt"])
        commit=datetime.fromisoformat(r["commit_dt"])
        assert r["commit_sha"]==boot
        assert commit==datetime.fromisoformat("2022-11-17T21:03:41+00:00")
        assert entry.date()==expected and entry.utcoffset()==timedelta(0)
        assert entry < commit
        assert expected.strftime("/%Y/%m/%d/") in r["entry_link"]
        assert re.search(r"/file_attachments/[0-9]+/[^/]+\.pdf$",r["entry_link"])
        assert r["entry_link"] not in seen
        seen.add(r["entry_link"])
    return rows
def crosscheck(rows, original):
    root=ET.parse(original)
    entries={(i.findtext("title"),i.findtext("link")): parsedate_to_datetime(i.findtext("pubDate"))
             for i in root.findall("channel/item")}
    assert len(entries)==42
    for r in rows:
        assert entries[r["entry_title"],r["entry_link"]]==datetime.fromisoformat(r["entry_dt"])
def compare(rows):
    results=[]
    for day in (1,7,30):
        for h in (13,14):
            cut=(anchor+timedelta(days=day)).replace(hour=h)
            date_only=[r for r in rows if datetime.fromisoformat(r["entry_dt"]).date()<=cut.date()]
            timely=[r for r in rows if datetime.fromisoformat(r["entry_dt"])<=cut]
            first_public_commit=[r for r in rows if datetime.fromisoformat(r["commit_dt"])<=cut]
            results.append([day,cut.isoformat(),len(date_only),len(timely),len(first_public_commit),
                            timely[-1]["entry_dt"] if timely else ""])
    return results
def write(v):
    with (B/"CUTOFFS.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["day","illustrative_cutoff_utc","date_only_inclusive","subscriber_feed_clock","archived_git_clock","latest_feed_record_utc"])
        w.writerows(v)
if __name__=="__main__":
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument("--bootstrap-rss",type=Path)
    opt=args.parse_args()
    rows=validate(read())
    if opt.bootstrap_rss:
        crosscheck(rows,opt.bootstrap_rss)
    v=compare(rows)
    assert [r[2:5] for r in v]==[[2,1,0],[2,2,0],[8,7,0],[8,8,0],[31,31,0],[31,31,0]]
    write(v)
    print("Checked 31 daily metadata rows and 6 timing comparisons; bootstrap feed matched:",bool(opt.bootstrap_rss))
