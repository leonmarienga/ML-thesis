from datetime import datetime, timedelta, timezone
from hashlib import sha256
from pathlib import Path
import re

root = Path(__file__).resolve().parent
EDT = timezone(timedelta(hours=-4))

def read_clock(blob):
    lines = blob.decode("ascii").splitlines()
    assert lines[:3] == ["381 ", "NWUS52 KGSP 271327", "LSRGSP"]
    assert lines.count("Preliminary Local Storm Report") == 1
    assert lines[5] == "National Weather Service Greenville-Spartanburg SC"
    issued = datetime.strptime(lines[6], "%I%M %p EDT %a %b %d %Y").replace(tzinfo=EDT)
    assert issued.strftime("%a") == lines[6].split()[3]
    issued = issued.astimezone(timezone.utc)
    assert issued.strftime("%d%H%M") == lines[1].split()[-1]
    assert len([x for x in lines if re.match(r"^[0-9]{4} [AP]M ",x)]) == 1
    event, location = lines[12:14]
    assert event[12:29].strip() == "Flash Flood"
    assert event[29:52].strip() == "6 E Huntersville"
    assert event[52:].strip() == "35.41N 80.73W"
    assert "Cabarrus" in location and "NC" in location and "Emergency Mngr" in location
    when = datetime.strptime(location[:10]+" "+event[:7], "%m/%d/%Y %I%M %p")
    when = when.replace(tzinfo=EDT).astimezone(timezone.utc)
    assert datetime.min.replace(tzinfo=timezone.utc) < when <= issued
    assert "Poplar Tent Road at Cox Mill Road closing" in "\n".join(lines)
    return when, issued

blob = (root/"native.txt").read_bytes()
assert sha256(blob).hexdigest() == "8750232a292badd3c05d27d33a2d2dd7e138c4963c720a2731efaba6bcaa0cde"
event, issue = read_clock(blob)
stamp = issue.strftime("%Y%m%d%H%M")+"-KGSP-NWUS52-LSRGSP"
assert (root/"index_excerpt.txt").read_text() == (
    f'href="https://mesonet.agron.iastate.edu/p.php?pid={stamp}">LSRGSP</a> @13:27<br />\n')
assert issue-event == timedelta(minutes=4)
states = []
for minute in (22,25,30):
    cutoff = issue.replace(minute=minute)
    states.append((event<=cutoff,issue<=cutoff))
assert states == [(False,False),(True,False),(True,True)]
negative = [(b"271327\n", b"271327 COR\n"), (b"927 AM EDT",b"927 AM EST"),
            (b"0923 AM",b"0929 AM"),(b"09/27/2024",b"09/28/2024")]
for old,new in negative:
    assert blob.count(old)==1
    try:
        read_clock(blob.replace(old,new))
    except (AssertionError, ValueError):
        pass
    else:
        raise AssertionError("negative mutation passed: "+repr(old))
print(f"Verified exact source, index anchor, event={event.isoformat()}, issue={issue.isoformat()}, "
      "lag=4 min, three cutoff contrasts, four mutations rejected; receipt unknown")
