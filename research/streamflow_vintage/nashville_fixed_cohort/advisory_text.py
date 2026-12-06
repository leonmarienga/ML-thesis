"""Secondary provenance check of quoted stage and level, not forecast scoring."""
import csv
from datetime import datetime as DT, timedelta, timezone
from decimal import Decimal, ROUND_HALF_UP
from hashlib import sha256
import json
import re
import sys
from zipfile import ZipFile

CST=timezone(timedelta(hours=-6))

def main(grid,members):
    with open(grid,newline="") as f:
        rows={DT.fromisoformat(r["utc"]):r["value_ft"] for r in csv.DictReader(f,delimiter="\t")}
    out=[]
    with ZipFile(members) as z:
        for f in z.infolist():
            product, stamp, digest=f.filename.removesuffix(".txt").split("_")
            b=z.read(f)
            assert sha256(b).hexdigest()==digest and product=="FLSOHX"
            seg=[s for s in b.decode().split("$$") if re.search(r"(?m)^/NAST1\.",s)]
            assert len(seg)==1
            source=DT.strptime(stamp,"%Y%m%d%H%M").replace(tzinfo=timezone.utc)
            m=re.search(r"At (\d{1,2}:\d{2} [AP]M) CST (\w+) the stage was ([\d.]+) feet",seg[0])
            assert m
            tm=DT.strptime(m[1],"%I:%M %p")
            localissue=source.astimezone(CST)
            candidates=[(localissue-timedelta(days=i)).replace(hour=tm.hour,minute=tm.minute) for i in range(2)]
            fits=[t for t in candidates if t<=source and t.strftime("%A")==m[2]]
            assert len(fits)==1
            observed=rows[fits[0]]
            level=re.search(r"Flood stage is ([\d.]+) feet",seg[0])
            out.append(dict(authored=source.isoformat(),sample= fits[0].astimezone(timezone.utc).isoformat(),
                      archive_ft=observed or None,reported_ft=m[3],level_text_ft=level[1] if level else None,
                      rounds_to_report=Decimal(observed).quantize(Decimal("0.1"),rounding=ROUND_HALF_UP)==Decimal(m[3]) if observed else None))
    print(json.dumps(out,sort_keys=True,indent=2))
if __name__=="__main__":
    main(*sys.argv[1:])
