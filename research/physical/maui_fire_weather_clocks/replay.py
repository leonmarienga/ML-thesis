"""Replay the 12 pinned historical PHFO bulletins for the 2023 HIZ218 zone."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
import json
import re
import sys

home = Path(__file__).parent
root = Path(sys.argv[1])
UTC = timezone.utc
HST = timezone(timedelta(hours=-10))
TARGET = 218

def utc_token(token):
    return None if token == "000000T0000Z" else datetime.strptime(token, "%y%m%dT%H%MZ").replace(tzinfo=UTC)

def utc_str(d):
    return d.isoformat(timespec="minutes").replace("+00:00", "Z") if d else None

def zones(tokens):
    out = set()
    for token in tokens.split("-"):
        limits = [int(x) for x in token.removeprefix("HIZ").split(">")]
        out.update(range(limits[0], limits[-1]+1))
    return out

bulletins = []
carry = {}
origin = "https://mesonet.agron.iastate.edu/api/1/nwstext/"
for entry in (home / "BULLETIN_SHA256SUMS").read_text().splitlines():
    expected, name = entry.split()
    data = (root / name).read_bytes()
    if sha256(data).hexdigest() != expected:
        sys.exit("Digest mismatch: " + name)
    raw = data.decode("utf8")
    issued = datetime.strptime(name[:12], "%Y%m%d%H%M").replace(tzinfo=UTC)
    assert re.search(r"^WWHW80 PHFO " + issued.strftime("%d%H%M")+r"\b",raw,re.M)
    local = issued.astimezone(HST)
    assert local.strftime("%-I%M %p HST %a %b %-d %Y") in raw
    relevant = []
    wanted = False
    for line in raw.splitlines():
        segment = re.fullmatch(r"HIZ([0-9>HIZ-]+)-\d{6}-",line.strip())
        if segment:
            wanted = TARGET in zones(segment[1])
            continue
        match = re.fullmatch(r"/O\.([A-Z]{3})\.PHFO\.FW\.([AW])\.(\d{4})\.([\dTZ]+)-([\dTZ]+)/",line.strip())
        if match and wanted:
            action, significance, event, start, end = match.groups()
            key = (significance, event)
            s,e = utc_token(start),utc_token(end)
            if s is None:
                if action not in {"CON","EXT","CAN"} or key not in carry:
                    sys.exit("Cannot inherit a start without a verified prior version")
                s = carry[key]
            carry[key] = s
            assert e > s
            relevant.append(dict(action=action, kind="watch" if significance=="A" else "warning",
                                 event=event, raw_start=start, valid_start=utc_str(s), valid_end=utc_str(e)))
    assert relevant
    selected = [cmd for cmd in relevant if cmd["action"] in {"NEW","CON","EXT","CAN"}]
    assert len(selected)==1
    bulletins.append(dict(issued_utc=utc_str(issued), issued_hst=local.isoformat(timespec="minutes"),
                          source_url=origin+name.removesuffix(".txt"), commands=relevant))

cutoffs = [
    "2023-08-06T13:32Z", "2023-08-06T13:33Z", "2023-08-07T13:14Z", "2023-08-07T13:15Z",
    "2023-08-07T15:59Z", "2023-08-07T16:00Z", "2023-08-08T13:16Z", "2023-08-08T13:17Z",
    "2023-08-09T00:55Z", "2023-08-09T01:38Z", "2023-08-09T01:39Z",
    "2023-08-09T13:17Z", "2023-08-09T13:18Z", "2023-08-09T16:00Z",
    "2023-08-10T01:03Z", "2023-08-10T01:04Z", "2023-08-10T04:00Z",
    "2023-08-10T06:48Z", "2023-08-10T06:49Z", "2023-08-10T07:00Z",
]
replay = []
for t in cutoffs:
    candidates = [b for b in bulletins if b["issued_utc"] <= t]
    if not candidates:
        replay.append([t,None,"no_prior_bulletin_in_subset"])
        continue
    b = candidates[-1]
    chosen = next(cmd for cmd in b["commands"] if cmd["action"] in {"NEW","CON","EXT","CAN"})
    if chosen["action"] == "CAN":
        state = "warning_cancelled"
    elif t < chosen["valid_start"]:
        state = chosen["kind"]+"_announced"
    elif t < chosen["valid_end"]:
        state = chosen["kind"]+"_in_selected_window"
    else:
        state = "outside_selected_window"
    replay.append([t,b["issued_utc"],state])
print(json.dumps(dict(fire_zone="HIZ218",bulletins=bulletins,replay=replay),indent=2))
