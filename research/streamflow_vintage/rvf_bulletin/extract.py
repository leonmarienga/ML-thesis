"""Extract bounded SHEC1 HGIFE stage forecasts from archived RN bulletins."""
import csv
from datetime import datetime, timedelta, timezone
from decimal import Decimal
from hashlib import sha256
from io import StringIO
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
Z = timezone.utc
PST = timezone(timedelta(hours=-8))
ZIP_HASH = "1ae51bc7c9e608365749669375605aa08202eef293774b2ee787662276341023"
CLOCK_HASH = "49dbc4a2a118dcf27986e167bcd6202a8898bd5d6a930cf538313f1a642cbddf"
NAMES = ("202402041609","202402042126","202402050347","202402051040","202402051707")


def require(ok,msg):
    if not ok:
        raise ValueError(msg)


def pinned(path, expected):
    data = path.read_bytes()
    require(sha256(data).hexdigest()==expected, ("hash mismatch",path.name))
    return data


def exactly(raw, pattern):
    a = re.findall(pattern,raw,re.M)
    require(len(a)==1,("not unique",pattern,a))
    return a[0]


def main():
    archive = Path(sys.argv[1])
    pinned(archive, ZIP_HASH)
    prior = json.loads(pinned(Path(sys.argv[2]), CLOCK_HASH))
    graphical = {x["provider_posted_utc"]:x["query"] for x in prior["rows"] if x["status"]=="plot"}
    headers = []
    results = []
    with ZipFile(archive) as z:
        require(sorted(z.namelist())==[f"RVFRN _{k}.txt" for k in NAMES], "bounded roster changed")
        for k in NAMES:
            member = f"RVFRN _{k}.txt"
            raw = z.read(member)
            text = raw.decode("ascii").replace("\r","")
            wmo = exactly(text,r"^FGUS56 KRSA (\d{6})[ \t]*$")
            exactly(text,r"^RVFRN[ \t]*$")
            exactly(text,r"^NOTE:[ \t]+ALL TIMES IN SHEF ENCODED MESSAGES BELOW ARE UTC[ \t]*$")
            display, where, day, yr = exactly(text,
                r"^(\d{3,4} [AP]M) PST [A-Z]{3} ([A-Z]{3}) (\d{2}) (\d{4})[ \t]*$")
            hhmm, ampm = display.split()
            issue = datetime.strptime(f"{hhmm[:-2]}:{hhmm[-2:]} {ampm} {where} {day} {yr}","%I:%M %p %b %d %Y").replace(tzinfo=PST).astimezone(Z)
            require(issue.strftime("%Y%m%d%H%M")==k,"filename different from bulletin clock")
            heading = issue.replace(day=int(wmo[:2]),hour=int(wmo[2:4]),minute=int(wmo[4:]))
            sim_date, sim_clock = exactly(text,r"^SIM\s+(\d{2}/\d{2}/\d{4}) @ (\d{4}) UTC[ \t]*$")
            sim = datetime.strptime(sim_date+sim_clock, "%m/%d/%Y%H%M").replace(tzinfo=Z)
            dt, hour, dc, series = exactly(text,
                r"^\.ER SHEC1 (2024020[45]) Z DH(\d{2})/DC(\d{12})/DUE/HGIFE/DIH01[ \t]*\n"
                r"((?:^\.ER\d+[ \t]+[^\n]+\n)+)")
            require(dc==sim.strftime("%Y%m%d%H%M") and sim<=issue<=heading, "clock inconsistency")
            start = datetime.strptime(dt+hour,"%Y%m%d%H").replace(tzinfo=Z)
            require(start>heading,"first forecast not future relative to bulletin")
            values = []
            for n,line in enumerate(series.splitlines(),1):
                m = re.fullmatch(r"\.ER(\d+)[ \t]+(.+?)[ \t]*",line)
                require(m and int(m.group(1))==n,"continuation order changed")
                require(not (n>1 and not previous),"missing continuation delimiter")
                previous = m.group(2).endswith("/")
                nums = m.group(2).removesuffix("/").split("/")
                require(nums and all(re.fullmatch(r"\s*\d+\.\d\s*",v) for v in nums),"invalid stage or sentinel")
                values.extend(Decimal(v.strip()) for v in nums)
            require(values,"empty forecast block")
            graphical_key = graphical.get(sim.isoformat())
            headers.append(dict(member=member, sha256=sha256(raw).hexdigest(), shef_created_utc=sim.isoformat(),
                  bulletin_display_utc=issue.isoformat(), wmo_heading_utc=heading.isoformat(),
                  graphic_posted_label_matches_shef_creation=graphical_key, first_valid_utc=start.isoformat(),
                  last_valid_utc=(start+timedelta(hours=len(values)-1)).isoformat(), stage_values=len(values)))
            results.extend((k, (start+timedelta(hours=i)).isoformat(), str(v)) for i,v in enumerate(values))
    s=StringIO(newline="")
    writer=csv.writer(s,lineterminator="\n")
    writer.writerow(("bulletin_id_minute_utc","stage_valid_utc","stage_ft"))
    writer.writerows(results)
    meta=dict(station="SHEC1", records=headers, bulletin_count=len(headers), stage_values=len(results),
              decoded_csv_sha256=sha256(s.getvalue().encode()).hexdigest(),
              verification=False, receipt_proved=False, iem_zip_sha256=ZIP_HASH, graphical_receipt_sha256=CLOCK_HASH)
    print(json.dumps(meta,indent=2,sort_keys=True))
    Path(sys.argv[3]).write_text(s.getvalue())


if __name__=="__main__":
    main()
