"""Audit four fixed CNRFC RVF archive queries and pinned HADS heading candidates."""
import gzip
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
BASE = "https://www.cnrfc.noaa.gov"
Z = timezone.utc
PST = timezone(timedelta(hours=-8))
CASES = ("2024-02-04-06", "2024-02-04-12", "2024-02-04-18", "2024-02-05-12")
HADS = "1dd4d3c3cbe5b3befc4dc506b44e4df95fc0784ca4232c5f6dc8a739f13f4707"


def require(ok, description):
    if not ok:
        raise ValueError(description)


def extract(raw, pattern):
    found = re.findall(pattern, raw, re.I)
    require(len(found) == 1, ("ambiguous extraction", pattern, found))
    return found[0]


def head_row(observations, t, inclusive=False):
    candidates = []
    for row in observations:
        obs, head = (datetime.fromisoformat(row[k]) for k in ("observation_utc", "heading_utc"))
        if row["code"] == "HGIRG" and obs.date() == t.date() and (head < t or (inclusive and head == t)):
            candidates.append((head, row))
    return max(candidates)[1] if candidates else None


def main():
    hads = Path(sys.argv[1]).read_bytes()
    require(sha256(hads).hexdigest() == HADS, "pinned HADS receipt changed")
    records = json.loads(gzip.decompress(hads))["station_rows"]
    result = []
    for stem in CASES:
        date, cycle = stem.rsplit("-",1)
        t = datetime.fromisoformat(f"{date}T{cycle}:00:00+00:00")
        html = gzip.decompress((HERE/f"{stem}.html.gz").read_bytes()).decode()
        selected = extract(html,r"<strong>Selected Date:\s+([^<]+)</strong>").strip()
        require(t.strftime("%m/%d/%Y") in selected and f"{cycle}-" in selected,
                (stem,selected))
        require('NAPA RIVER - SAINT HELENA (SHEC1)' in html, "wrong station")
        img = extract(html,r'<img src="([^"]+(?:_rvf|defaultRVF)\.png)"')
        row = dict(query=stem, archive_bucket_utc=t.isoformat(), selector_label=selected,
                   image=BASE+img, decision_time_receipt_verified=False)
        if "defaultRVF" not in img:
            require(img.endswith(t.strftime(f"SHEC1.%m%d%Y.{cycle}_rvf.png")), (stem,img))
            # Independent OCR of retained header-only image, then validate date/range.
            prepared = subprocess.check_output(["convert",str(HERE/f"header-{stem}.png"),
                                                "-resize","200%","png:-"])
            txt = subprocess.check_output(["tesseract","stdin","stdout","--psm","6"],
                                          input=prepared,stderr=subprocess.DEVNULL,text=False).decode()
            require("SHEC1" in txt and "Verification Plot" in txt, "wrong plot header")
            dates = []
            for label in ("Forecast Posted", "Graphic Created"):
                d, h, ap = extract(txt,label+r": (\d\d/\d\d/\d{4}) at (\d{1,2}:\d\d) (AM|PM) PST")
                dates.append(datetime.strptime(f"{d} {h} {ap}","%m/%d/%Y %I:%M %p").replace(tzinfo=PST).astimezone(Z))
            posted, created = dates
            sent = (HERE/f"{stem}.img.headers").read_text()
            modified = parsedate_to_datetime(extract(sent,r"(?m)^last-modified:\s*([^\r\n]+)")).astimezone(Z)
            require(t <= posted < t+timedelta(hours=6) and posted < created and
                    timedelta()<=modified-created<timedelta(minutes=1), (stem,dates,modified))
            row.update(status="plot", provider_posted_utc=posted.isoformat(),
                       graphic_created_utc=created.isoformat(), object_last_modified=modified.isoformat(),
                       posted_after_bucket_start_minutes=int((posted-t).total_seconds())//60,
                       graphic_created_after_posted_minutes=int((created-posted).total_seconds())//60,
                       hads_stage_strictly_before_posted_heading_only=head_row(records,posted),
                       hads_stage_at_or_before_posted_heading_only=head_row(records,posted,True))
        else:
            row["status"]="placeholder_not_a_forecast"
        result.append(row)
    print(json.dumps({"station":"SHEC1","flood_episodes":1,"scored_rows":0,"rows":result},
                     indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
