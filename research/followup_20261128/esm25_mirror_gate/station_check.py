"""Verify ESM discovery axes against exact historical RAN StationXML epochs."""
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import csv,json,sys,xml.etree.ElementTree as ET
T=datetime.fromisoformat("2016-10-30T06:40:18")
def active(node):
    start,end=(node.get(k) for k in ("startDate","endDate"))
    return bool(start and datetime.fromisoformat(start)<=T and (not end or T<=datetime.fromisoformat(end)))
def run(archive, discovery):
    with discovery.open(newline="") as f: rows=list(csv.DictReader(f,delimiter=";"))
    if len(rows)!=2 or {r["station_code"] for r in rows}!={"AMT","NRC"}: raise ValueError("expected both known fixtures")
    results={}
    with ZipFile(archive) as z:
        for r in rows:
            assert r["esm_event_id"]=="EMSC-20161030_0000029"
            assert r["network_code"]=="IT" and r["location_code"]=="" and r["channel_code"]=="HG"
            sta=r["station_code"]; raw=z.read(sta+".IT.xml")
            tree=ET.fromstring(raw)
            channels=[c for n in tree.findall("{*}Network") if n.get("code")=="IT" for s in n.findall("{*}Station")
                      if s.get("code")==sta and active(s) for c in s.findall("{*}Channel")
                      if c.get("locationCode")=="" and active(c)]
            matches={}
            for component in ("u","v","z"):
                suffix=r[component+"_channel_code"] if component!="z" else "Z"
                code=r["channel_code"]+suffix
                [channel]=[c for c in channels if c.get("code")==code]
                az,dip=(float(channel.findtext("{*}"+x)) for x in ("Azimuth","Dip"))
                if component!="z": assert (az,dip)==(float(r[component+"_azimuth_deg"]),float(r[component+"_inclination_deg"])) and dip==0
                else: assert abs(dip)==90
                matches[code]={"azimuth":az,"dip":dip,"start":channel.get("startDate"),"end":channel.get("endDate"),"location":channel.get("locationCode")}
            results[sta]={"xml_sha256":sha256(raw).hexdigest(),"channels":matches}
    return {"station_bundle_sha256":sha256(archive.read_bytes()).hexdigest(),"esm_csv_sha256":sha256(discovery.read_bytes()).hexdigest(),"event_epoch_utc":"2016-10-30 06:40:18","fixtures":results}
if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1]),Path(sys.argv[2])),indent=2,sort_keys=True))
