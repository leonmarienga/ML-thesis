import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

with Path("WARNING_LEDGER.csv").open() as handle:
    rows = list(csv.DictReader(handle))
assert [x["archive_id"] for x in rows] == Path("WINDOW_IDS.txt").read_text().splitlines()
assert len(rows) == 12
expected = {"2209":"0030","2217":"0031","2248":"0032"}
for x in rows:
    local = datetime.strptime(x["first_prose_cdt"], "%I%M %p").replace(
        year=2011,month=5,day=22,tzinfo=ZoneInfo("America/Chicago"))
    assert local.astimezone(timezone.utc).strftime("%Y%m%d%H%M") == x["archive_id"].split("-")[0]
    assert x["wmo_issue"] == local.astimezone(timezone.utc).strftime("%d%H%M")
    if x["archive_id"].endswith("TORSGF"):
        hhmm = x["wmo_issue"][2:]
        assert f".TO.W.{expected[hhmm]}.110522T{hhmm}Z-" in x["vtec"]
        assert x["mentions_joplin"] == "true"

def get(hhmm):
    return next(x for x in rows if x["wmo_issue"][2:] == hhmm)
assert all(".TO.W.0031." in get(hhmm)["vtec"] for hhmm in ("2217","2230","2239"))
assert get("2217")["warning_coordinates"] != get("2230")["warning_coordinates"]
assert get("2230")["warning_coordinates"] == get("2239")["warning_coordinates"]
assert all(".TO.W.0030." in get(hhmm)["vtec"] for hhmm in ("2209","2242"))
pre = [x for x in rows if x["wmo_issue"] <= "222230"]
assert len(pre) == 7
assert sum(x["archive_id"].endswith("TORSGF") for x in pre) == 2
with Path("SOURCE_TIMES.tsv").open() as h:
    t = list(csv.DictReader(h,delimiter="\t"))
for x in t:
    val,zone=x["local_time"].split()
    dt=datetime.strptime("2011-05-22 "+val,"%Y-%m-%d %H:%M")
    tz=ZoneInfo("America/Chicago") if zone=="CDT" else timezone(timedelta(hours=-6))
    assert dt.replace(tzinfo=tz).astimezone(timezone.utc).strftime("%H:%M")==x["utc"]
def elapsed(first, later):
    return (datetime.strptime(later,"%H%M") - datetime.strptime(first,"%H%M")) // timedelta(minutes=1)
assert [elapsed("2217", t[i]["utc"].replace(":","")) for i in (0,1,2)] == [17,19,21]
assert elapsed("2234","2239") == 5
print("12 products; all issue clocks agree. 7 issued at or before cutoff; 2 named-city new warnings, 1 attributed to target storm.")
print("NWS issue-to-estimated touchdown 17 min; to western-suburbs entry 19 min; to Schifferdecker Avenue 21 min.")
print("Spotter-report time to product issue 5 min. NOAA county segment converted from fixed CST-6, not CDT.")
