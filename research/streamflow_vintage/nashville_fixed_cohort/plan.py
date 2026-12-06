"""Produce the fixed request roster; never reads archive outcomes or makes requests."""
from datetime import datetime, timedelta, timezone
import csv
import sys

DAY = timedelta(days=1)
STEP = timedelta(minutes=30)
START = datetime(2022, 1, 1, tzinfo=timezone.utc)
END = datetime(2022, 4, 1, tzinfo=timezone.utc)
PAD_START = START - 2 * DAY
PAD_END = END + 2 * DAY

def utc(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")

def plan():
    assert (END - START) // STEP == 4320
    assert (PAD_END - PAD_START) // STEP + 1 == 4513
    cursor = PAD_START
    while cursor < PAD_END:
        stop = min(cursor + 7 * DAY, PAD_END)
        for source, key, interval in (
            ("IEM", "FLWOHX/KOHX", "[start,end)"),
            ("IEM", "FLSOHX/KOHX", "[start,end)"),
            ("USGS", "USGS-03431500/00065/00011", "[start,end]"),
        ):
            yield source, key, utc(cursor), utc(stop), interval
        cursor = stop

if __name__ == "__main__":
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["archive", "entity", "start_utc", "end_utc", "interval"])
    w.writerows(plan())
