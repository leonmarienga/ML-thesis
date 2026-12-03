"""Extract scoped public warning evidence; no loss or injury fields."""
import csv
from datetime import datetime, timedelta
from hashlib import sha256
from pathlib import Path
import re
import sys

def main(folder, writer):
    writer.writerow(("archive_id","bytes","sha256","wmo_issue","first_prose_cdt","vtec","mentions_joplin","warning_coordinates"))
    for path in sorted(folder.glob("*.txt")):
        r = path.read_bytes()
        lines = r.decode().splitlines()
        s = "\n".join(lines)
        m = re.search(r"^((?:WF|WW)US53) KSGF (\d{6})", s, re.M)
        assert m and m[1] == path.stem.split("-")[2]
        assert m[2] == path.stem[6:12]
        times = re.findall(r"^(\d{3,4}) (AM|PM) CDT SUN MAY 22 2011\s*$", s, re.M)
        assert times and len(set(times)) == 1
        t, ap = times[0]
        prose = datetime.strptime(t+" "+ap, "%I%M %p")
        utc = prose + timedelta(hours=5)
        assert utc.strftime("%H%M") == m[2][2:]
        vtec = re.findall(r"^/(O\.[A-Z]+\.KSGF\.[A-Z]+\.[A-Z]+\.\d{4}\.[^/]+)/", s, re.M)
        p = re.findall(r"^LAT\.\.\.LON ([0-9 ]+)\s*\n((?: +[0-9][0-9 ]*\n)*)", s,re.M)
        g = [" ".join((a+" "+b).split()) for a,b in p]
        mentions = re.search(r"\bJOPLIN\b",s) is not None
        writer.writerow((path.stem,len(r),sha256(r).hexdigest(),m[2],t+" "+ap,
                         ";".join(vtec),str(mentions).lower(),";".join(g)))
if __name__ == "__main__":
    main(Path(sys.argv[1]), csv.writer(sys.stdout, lineterminator="\n"))
