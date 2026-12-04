"""Independent SQL as-of selector over extracted notice vintages."""
import csv, sqlite3
from collections import Counter
from pathlib import Path

root=Path(__file__).resolve().parent
def rows(f):
    with (root/f).open() as src:
        return list(csv.DictReader(src,delimiter="\t"))
notice=rows("VINTAGES.tsv"); replay=rows("CLOCK_REPLAY.tsv")
assert len(notice)==7 and len(replay)==20
assert len(set((r["id"],r["cutoff_exclusive"]) for r in replay))==20
with sqlite3.connect(":memory:") as sql:
    sql.execute("create table src(k,posted,issued,phase,ending)")
    sql.executemany("insert into src values(?,?,?,?,?)",[
        (r["id"],r["archive_issue_date"],r["notice_issue_date"],r["date_status"],r["end"]) for r in notice])
    for r in replay:
        candidate=sql.execute(
            "select phase,ending from src where k=? and posted<? order by posted desc,issued desc limit 1",
            (r["id"],r["cutoff_exclusive"])).fetchone()
        expected=candidate or ("NO_PRIOR_ARCHIVE","")
        assert expected==(r["status"],r["documented_end"])
        if expected[1]: assert expected[1]==r["current_registry_end_for_comparison_only"]
stats=Counter(r["status"] for r in replay)
assert stats=={"NO_PRIOR_ARCHIVE":6,"CONTINUING":4,"CLOSED":10}
assert {r["id"] for r in replay if r["status"]=="CONTINUING"}=={"DR-4933-IN","DR-4935-TX"}
assert all(not r["documented_end"] for r in replay if r["status"]!="CLOSED")
print("Verified 20 as-of decisions: 6 no prior archive, 4 continuing, 10 closed.")
