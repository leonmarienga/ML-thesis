"""Select authentic operational-report editions using three explicit clock rules."""
import csv
from datetime import datetime, time, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
import sys

BASE = Path(__file__).resolve().parent
raw, catalog = BASE / "STATUS.csv", Path(sys.argv[1])
with raw.open(newline="") as f:
    status = list(csv.DictReader(f))
with catalog.open(newline="") as f:
    source = {r["entry_link"]: r["entry_dt"] for r in csv.DictReader(f)}
assert len(source) == 31
assert len(status) == 3
assert len({s["source_url"] for s in status}) == 3
clock = {}
for s in status:
    p = s["date_us_eastern"]
    assert p.replace("-", "/") in s["source_url"]
    nominal = datetime.fromisoformat(p+"T"+s["nominal_time_et"]).replace(tzinfo=ZoneInfo("America/New_York")).astimezone(timezone.utc)
    assert nominal.time() == time(12,30)
    assert source[s["source_url"]] == s["catalog_entry_utc"]
    subscriber = datetime.fromisoformat(s["catalog_entry_utc"])
    clock[p] = (nominal, subscriber)
assert [(b-a).total_seconds() for a,b in clock.values()] == [2689,2580,1515]
assert all(int(r["hhs_dmat_count"]) == 7 and r["maxwell_staging_reported"] == "1" for r in status)

results = []
for d,h,m in ((5,13,0),(5,14,0),(6,13,0),(6,14,0),(7,12,45),(7,13,0)):
    cut = datetime(2022,10,d,h,m,tzinfo=timezone.utc)
    for j,rule in enumerate(("nominal_title","subscriber_proxy")):
        eligible = [s for s in status if clock[s["date_us_eastern"]][j] <= cut]
        r = eligible[-1] if eligible else {}
        results.append([cut.isoformat(),rule,*(r.get(k,"unknown") for k in
                       ("date_us_eastern","region_viii_imat_city","fed_sar_coordination_status","dr4673_new_amendment_listed"))])
# Independently transcribed expectations; a missing edition is not absence.
assert [r[2][8:] if r[2]!="unknown" else r[2] for r in results] == ["05","unknown","05","05","06","05","06","06","07","06","07","07"]
assert results[4][3:]==["Kissimmee","operational_in_Orlando","1"]
assert results[5][3:]==["Miami","operational_in_Orlando","0"]
assert results[8][3:]==["Kissimmee","reported_demobilized","0"]
assert results[9][3:]==["Kissimmee","operational_in_Orlando","1"]
with (BASE/"CUTOFF_SELECTIONS.csv").open("w",newline="") as o:
    w=csv.writer(o,lineterminator="\n")
    w.writerow(("cutoff_utc","selection_clock","edition_date","region_viii_imat_city","fed_sar_coordination_status","dr4673_new_amendment_listed"))
    w.writerows(results)
print("Verified 3 exact catalog joins and 12 cutoff selections. Strict public/received acceptance not assigned.")
