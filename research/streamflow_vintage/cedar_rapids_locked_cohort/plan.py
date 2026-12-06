"""Reconstruct the frozen Cedar Rapids request roster; no network I/O."""
import csv
from datetime import datetime, timedelta, timezone
import sys

START = datetime(2022, 1, 1, tzinfo=timezone.utc)
END = datetime(2022, 4, 1, tzinfo=timezone.utc)
DAY = timedelta(days=1)
PAD_START, PAD_END = START - 2*DAY, END + 2*DAY
GRID = timedelta(minutes=30)
SERIES = (
    ("IEM", "FLWDVN/KDVN", "[start,end)"),
    ("IEM", "FLSDVN/KDVN", "[start,end)"),
    ("USGS", "USGS-05464500/00065/00011", "[start,end]"),
)


def roster():
    cursor = PAD_START
    while cursor < PAD_END:
        stop = min(cursor + 7*DAY, PAD_END)
        for archive, entity, interval in SERIES:
            yield (archive, entity, cursor, stop, interval)
        cursor = stop


def verify(rows):
    assert (END - START)//GRID == 4320
    assert (PAD_END - PAD_START)//GRID + 1 == 4513
    assert len(set(rows)) == len(rows) == 42
    for archive, entity, interval in SERIES:
        series=[(a,b) for x,k,a,b,bounds in rows if (x,k,bounds)==(archive,entity,interval)]
        assert len(series)==14 and series[0][0]==PAD_START and series[-1][1]==PAD_END
        assert all(t[1] == s[0] for t,s in zip(series,series[1:]))
        assert sum((b-a)//DAY for a,b in series)==94


if __name__ == "__main__":
    rows = list(roster())
    verify(rows)
    w=csv.writer(sys.stdout,delimiter="\t",lineterminator="\n")
    w.writerow(("archive","entity","start_utc","end_utc","interval"))
    for x,k,a,b,bounds in rows:
        w.writerow((x,k,a.strftime("%Y-%m-%dT%H:%M:%SZ"),b.strftime("%Y-%m-%dT%H:%M:%SZ"),bounds))
