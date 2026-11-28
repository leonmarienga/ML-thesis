#!/usr/bin/env python3
"""Cross-check emitted archive counts and calendar gating without fetching sources."""
import csv
import json
import sqlite3
import sys
from pathlib import Path
from inventory import NUM, utc_label
d=Path(sys.argv[1])
con=sqlite3.connect(":memory:")
con.execute("CREATE TABLE links(event TEXT,url TEXT,clock TEXT,issued TEXT)")
with (d/"index-links.csv").open(newline="") as f:
    con.executemany("INSERT INTO links VALUES(?,?,?,?)",
        ((r["event"],r["report_url"],r["clock_class"],r["index_issue_utc"]) for r in csv.DictReader(f)))
assert con.execute("SELECT COUNT(*) FROM (SELECT event,url FROM links GROUP BY event,url HAVING COUNT(*)>1)").fetchone()==(0,)
s=json.loads((d/"summary.json").read_bytes())
for k,q in {
    "archive_event_pages":"SELECT COUNT(DISTINCT event) FROM links WHERE event NOT LIKE '%helene%'",
    "archive_event_url_rows":"SELECT COUNT(*) FROM links WHERE event NOT LIKE '%helene%'",
    "archive_distinct_link_urls":"SELECT COUNT(DISTINCT url) FROM links WHERE event NOT LIKE '%helene%'",
    "distinct_link_urls":"SELECT COUNT(DISTINCT url) FROM links",
    "shared_cross_event_urls":"SELECT COUNT(*) FROM (SELECT url FROM links GROUP BY url HAVING COUNT(DISTINCT event)>1)",
    "explicit_archive_index_issue_clocks":"SELECT COUNT(*) FROM links WHERE event NOT LIKE '%helene%' AND issued!=''",
    "archive_date_only":"SELECT COUNT(*) FROM links WHERE event NOT LIKE '%helene%' AND clock='date_only'",
    "archive_no_index_issue_clock":"SELECT COUNT(*) FROM links WHERE event NOT LIKE '%helene%' AND clock='no_issue_clock'",
}.items():
    assert con.execute(q).fetchone()==(s[k],),k
assert con.execute("SELECT clock,COUNT(*) FROM links WHERE event LIKE '%helene%' GROUP BY clock ORDER BY clock").fetchall()==[
    ("explicit_index_issue_clock",13),("weekday_date_conflict",2)]
assert utc_label("Friday, September 27, 2024","4:00 PM EDT")=="2024-09-27T20:00Z"
assert utc_label("Friday, September 27, 2024","11:59 PM CDT")=="2024-09-28T04:59Z"
assert not utc_label("Tuesday, October 2, 2024","4:00 PM EDT")
try:
    utc_label("Friday, September 27, 2024","4:00 PM LOCAL")
except ValueError:
    pass
else:
    raise AssertionError("unknown timezone should fail")
assert NUM.search("Combined Report 9/25/2020") is None
assert int(NUM.search("Situation Report #14")[1])==14
print("SQL aggregate verification, explicit timezone rollover, conflict and number guards passed.")
