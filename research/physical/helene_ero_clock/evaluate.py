"""Clock extraction from only the IEM DBF, not the shape or outcomes."""
from datetime import datetime, timedelta, timezone
import csv
import hashlib
import json
from pathlib import Path
import struct
import sys
import zipfile

STAMP = "%Y%m%d%H%M"
SEAL = "b421aaa06a9c4663612cff6ff1e3bc0cbd095a85da3f04f47fc55cf7ed48466a"
SCHEMA = [("ISSUE", 12), ("EXPIRE", 12), ("PRODISS", 12), ("TYPE", 1),
          ("DAY", 18), ("THRESHOLD", 4), ("CATEGORY", 48), ("CYCLE", 18)]
START, END = "202409261200", "202409271200"
DAM, WEATHER = "202409262154", "202409270739"


def parse(s):
    field_count, hlen, rlen = struct.unpack_from("<IHH", s, 4)
    assert s[hlen-1] == 13
    assert len(s) in (hlen+field_count*rlen, hlen+field_count*rlen+1)
    if len(s) == hlen+field_count*rlen+1:
        assert s[-1] == 26
    spec = [(s[i:i+11].split(b"\0")[0].decode("ascii"), s[i+16])
            for i in range(32, hlen-1, 32)]
    assert spec == SCHEMA and rlen == 1+sum(w for _,w in spec)
    rows = []
    for k in range(field_count):
        row = s[hlen+k*rlen:hlen+(k+1)*rlen]
        assert row[0] == 32
        rec, j = {}, 1
        for name,w in spec:
            rec[name] = row[j:j+w].decode("ascii").strip()
            j += w
        assert rec["TYPE"] == "E" and ((rec["CATEGORY"] == "CATEGORICAL" and rec["THRESHOLD"] in ("MRGL","SLGT","MDT","HIGH")) or (rec["CATEGORY"] == rec["THRESHOLD"] == ""))
        assert time(rec["EXPIRE"]) > time(rec["ISSUE"])
        rows.append(rec)
    return rows


def time(x):
    assert len(x) == 12 and x.isdigit()
    return datetime.strptime(x, STAMP).replace(tzinfo=timezone.utc)


def mins(later, earlier):
    return (time(later)-time(earlier)) // timedelta(minutes=1)


def main():
    path = Path(sys.argv[1])
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SEAL
    with zipfile.ZipFile(path) as z:
        names = [n for n in z.namelist() if n.endswith(".dbf")]
        assert len(names) == 1
        dbf = z.read(names[0])
    rows = parse(dbf)
    if len(sys.argv) == 4 and sys.argv[2] == "--attributes":
        with Path(sys.argv[3]).open("w", encoding="ascii", newline="") as fp:
            writer = csv.DictWriter(fp, fieldnames=[k for k,_ in SCHEMA], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    products = {}
    blank_attributes = []
    for r in rows:
        k = (int(r["DAY"]), r["PRODISS"], r["ISSUE"], r["EXPIRE"])
        products.setdefault(k, set()).add(int(r["CYCLE"]))
        if not r["CATEGORY"]:
            blank_attributes.append(k)
    out = []
    for day, prod, issue, expire in sorted(products, key=lambda k:(k[1],k[0],k[2],k[3])):
        if expire != END:
            continue
        out.append(dict(day=day, prodiss=prod, valid_start=issue, valid_end=expire,
                        cycle=sorted(products[(day,prod,issue,expire)]), exact=issue==START,
                        overlap_minutes=max(0, mins(min(END,expire),max(START,issue))),
                        lead_dam_minutes=mins(DAM,prod), lead_weather_minutes=mins(WEATHER,prod)))
    panels = json.loads(Path(__file__).with_name("PANELS.json").read_text())
    for day,stamp,annotated in panels:
        assert annotated > 0
        match = [r for r in out if (r["day"],r["prodiss"]) == (day,stamp)]
        assert len(match) <= 1
        if match:
            match[0]["nhc_panel_hours"] = annotated
    print(json.dumps(dict(dbf_sha256=hashlib.sha256(dbf).hexdigest(),
                          dbf_attribute_rows=len(rows), edition_window_tuples=len(products),
                          blank_category_and_threshold=blank_attributes,
                          panel_match_count=sum("nhc_panel_hours" in r for r in out), rows=out),indent=2))


if __name__ == "__main__":
    main()
