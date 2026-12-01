"""Replay the exact two-edition Florence clock diagnostic without network or FEMA data."""
import argparse
from hashlib import sha256
from html import unescape
import json
from pathlib import Path
import re
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PINS = {
    "mirror-1101.html": "8d3a9a0f341c6830db6bcc4c8f61aaae7b25e2ff59d25122baab7e7d23946f68",
    "mirror-1134.html": "dda53b2ff22b33862630b732a736da455f4001258f04fbce80f999f01e163d2b",
    "iem.zip": "137c26a1325f884c5f9fea4e880dc42d206c2ba43e4b458cd8d42c577859950b",
}
DAY = "2018-09-14"

def group(expr, text):
    m = re.search(expr, text, flags=re.M)
    if m is None: raise ValueError(expr)
    return m.group(1)

def tokens(text):
    return " ".join(text.split())

def entry(tag, payload):
    h = group(r"^WTNT61 KNHC 14(\d{4})\s*$", payload)
    issued_edt = group(r"^(\d{3}) AM EDT Fri Sep 14 2018$", payload)
    issue = str(int(issued_edt)+400)
    valid = group(r"^SUMMARY OF [^\n]*?\.\.\.(\d{4}) UTC\.\.\.", payload)
    observed = group(r"^LOCATION\.\.\.(34\.2N 77\.8W)$", payload)
    press = int(group(r"^MINIMUM CENTRAL PRESSURE\.\.\.(\d+) MB", payload))
    wind = int(group(r"^MAXIMUM SUSTAINED WINDS\.\.\.(\d+) MPH", payload))
    direction = int(group(r"^PRESENT MOVEMENT\.\.\.[A-Z]+ OR (\d+) DEGREES", payload))
    state = ("confirmed" if "FINALLY MAKES LANDFALL" in payload else "imminent")
    page = unescape(group(r"(?s)<pre>(.*?)</pre>", (ROOT/f"mirror-{h}.html").read_text()))
    assert "TTAA00 KNHC DDHHMM" in page
    match = tokens(page.split("Hurricane Florence",1)[1].split("NNNN",1)[0])
    assert match==tokens(payload.split("Hurricane Florence",1)[1]),tag
    assert tag==issue and int(valid)<=int(h)<=int(issue)
    return dict(edition=tag,physical_hhmm=valid,wmo_heading_hhmm=h,body_issue_hhmm=issue,
                archive_filename_hhmm=tag,received_hhmm=None,location=observed,landfall=state,
                central_pressure_mb=press,sustained_wind_mph=wind,heading_deg=direction)

def replay():
    for file,pin in PINS.items():
        if sha256((ROOT/file).read_bytes()).hexdigest()!=pin: raise ValueError(f"pin mismatch: {file}")
    with ZipFile(ROOT/"iem.zip") as z:
        assert set(z.namelist())=={f"TCUAT1_20180914{t}.txt" for t in ("1105","1135")}
        records=[entry(t,z.read(f"TCUAT1_20180914{t}.txt").decode("ascii")) for t in ("1105","1135")]
    def at(c,col):
        return max((x["edition"] for x in records if x[col] and x[col]<=c),default=None)
    cuts=[]
    for c in ("1104","1110","1120","1134","1135","1136"):
        cuts.append(dict(cutoff_hhmm=c,physical=at(c,"physical_hhmm"),wmo=at(c,"wmo_heading_hhmm"),
                         issue_label=at(c,"body_issue_hhmm"),verified_receipt=at(c,"received_hhmm")))
    assert [r["physical"] for r in cuts]==["1105","1105","1135","1135","1135","1135"]
    assert [r["wmo"] for r in cuts]==["1105","1105","1105","1135","1135","1135"]
    assert [r["issue_label"] for r in cuts]==[None,"1105","1105","1105","1135","1135"]
    assert all(r["verified_receipt"] is None for r in cuts)
    return {"date_utc":DAY,"cycle":"AL062018","record_match":"All bulletin body tokens match across archives",
            "at_or_before_cutoff":True,"records":records,"cutoffs":cuts,"raw_sha256":PINS}

if __name__=="__main__":
    print(json.dumps(replay(),indent=2,sort_keys=True))
