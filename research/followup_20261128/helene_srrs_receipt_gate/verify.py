"""Recheck the bounded public NOAA archive match without treating archive dates as clocks."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

BASE = "https://www.ncei.noaa.gov/data/service-records-retention-system/access/anx/2024/09/28"
IEM_SHA = "0577128b7cd0ff88fb1d7c2696d02fceb98a949bccb5a9078bb4f6587a586007"
BODY_SHA = "4c51ae2ed03ac9f90e34f32251e307b56d7c9a24c57f1f3655c9264d5326a7ab"

def sha(b):
    return hashlib.sha256(b).hexdigest()

def body(b):
    m = re.search(rb"POST-TROPICAL CYCLONE HELENE FORECAST/ADVISORY NUMBER[^\n]*\n.*?\$\$\s*\n\s*FORECASTER[^\n]*",b,re.S)
    if not m:
        raise ValueError("Missing complete numbered WPC advisory")
    return b" ".join(m[0].split())

p=Path(sys.argv[1])
inventory=[]
hits=[]
for i in range(250,259):
    hour="02" if i<253 else "03"
    name=f"20240928{hour}_SRRS{i:04d}.ANX"
    raw=(p/(name+".scan")).read_bytes()
    records=list(csv.DictReader(raw.decode().splitlines()))
    assert records and all(row["Filename"]==name for row in records)
    for j,row in enumerate(records):
        hdr=" ".join(row["WMO Header"].replace("_"," ").split())
        h=hdr.split()
        if len(h)>=2 and h[:2]==["WTNT24","KWNH"]:
            offset,length=(int(row[k]) for k in ("Start Index","Byte Range"))
            hits.append((hour,name,j+2,offset,length,hdr,int(records[j+1]["Start Index"])))
    inventory.append({"url":f"{BASE}/{hour}/{name}.scan","bytes":len(raw),"rows":len(records),"sha256":sha(raw)})
assert hits==[("03","2024092803_SRRS0253.ANX",797,2683928,1283,"WTNT24 KWNH 280249",2685230)]
hour,name,row,offset,length,header,nxt=hits[0]
r=(p/"range.raw").read_bytes()
assert len(r)==1302
prefix,msg=r[:19],r[19:]
assert prefix==b"****0000001283****\n" and len(msg)==length
assert offset+len(msg)+19==nxt
assert re.match(re.escape(header.encode())+rb"[\r\n]+TCMAT4[\r\n]",msg)
assert sha(r)=="a761a8c9ca93c1bd91dffbde9a29fdf9a350191bf5410e1afec371b1a19fc583"
iem=Path(sys.argv[2]).read_bytes()
assert sha(iem)==IEM_SHA
a,b=body(msg),body(iem)
assert a==b and sha(a)==BODY_SHA
print(json.dumps({"provenance":"separate NOAA retention copy with same WMO identity and whitespace-normalized WPC body; no independent message receipt clock",
                  "issue_utc":"2024-09-28T02:49:00Z","nominal_utc":"2024-09-28T03:00:00Z",
                  "cutoff_utc":"2024-09-28T03:10:00Z","receipt_utc":None,"source":f"{BASE}/{hour}/{name}",
                  "scan_csv_line":row,"message_offset":offset,"message_length":length,
                  "http_range":[offset-19,offset+length-1],"record_sha256":sha(r),
                  "normalized_bulletin_sha256":sha(a),"index_rows":sum(s["rows"] for s in inventory),
                  "indexes":inventory},sort_keys=True,indent=2))
