"""Audit gage-to-reach identity directly in NOAA NWM v3 archive coordinates."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
import zstandard as zstd

ROOT="https://noaa-nwm-retrospective-3-0-pds.s3.amazonaws.com/CONUS/zarr/chrtout.zarr"


def need(x,msg):
    if not x: raise ValueError(msg)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ("table","raw","out"):
        p.add_argument(k,type=Path)
    a=p.parse_args()
    with a.table.open(newline="") as f:
        ids=[r["gage"] for r in csv.DictReader(f)]
    need(len(ids)==16 and len(set(ids))==16,"Roster")
    z=a.raw/"nwm-zmetadata.json"
    raw=z.read_bytes()
    m=json.loads(raw)["metadata"]
    need(m[".zattrs"]["model_configuration"]=="retrospective","Wrong NWM product")
    inputs={".zmetadata":{"url":ROOT+"/.zmetadata","sha256":hashlib.sha256(raw).hexdigest(),
                         "bytes":len(raw)}}
    def coordinate(name):
        filename=a.raw/("nwm-"+name+".zst")
        h=filename.read_bytes()
        layout=m[name+"/.zarray"]
        need(layout["shape"]==layout["chunks"]==[2776734] and layout["compressor"]["id"]=="zstd" and not layout["filters"],"Wrong coordinate layout")
        d=np.dtype(layout["dtype"])
        data=zstd.ZstdDecompressor().decompress(h,max_output_size=d.itemsize*layout["shape"][0])
        val=np.frombuffer(data,dtype=d)
        need(len(val)==layout["shape"][0],"Incomplete decode")
        inputs[name]={"url":ROOT+"/"+name+"/0","sha256":hashlib.sha256(h).hexdigest(),"bytes":len(h)}
        return val
    g=np.char.strip(np.char.strip(coordinate("gage_id"),b"\x00"))
    f=coordinate("feature_id")
    ts=m["streamflow/.zarray"]
    dates=m["time/.zattrs"]
    matches={}
    for name in ids:
        i=np.flatnonzero(g==name.encode())
        paths=[{"index":int(k),"reach_id":int(f[k]),"streamflow_feature_chunk":int(k)//ts["chunks"][1]} for k in i]
        matches[name]={"raw_archive_matches":paths,"count":len(paths),"verified_current_nwps_agreement":None}
        endpoint=a.raw/("nwps-"+name+".json")
        if endpoint.exists():
            h=endpoint.read_bytes(); payload=json.loads(h)
            match=len(paths)==1 and payload["usgsId"]==name and int(payload["reachId"])==paths[0]["reach_id"]
            matches[name].update({"verified_current_nwps_agreement":match,"nwps_lid":payload["lid"],
                "nwps_metadata_url":"https://api.water.noaa.gov/nwps/v1/gauges/"+name,
                "nwps_metadata_sha256":hashlib.sha256(h).hexdigest()})
    need(all(matches[n]["verified_current_nwps_agreement"] for n in ("07378500","07377500")),"Two preselected cross-checks failed")
    out={"model":"NOAA NWM v3 retrospective WRF-Hydro", "model_archive_strictly_not_forecast":True,
         "shape":ts["shape"],"chunks":ts["chunks"],"time_calendar":dates["calendar"],
         "time_units":dates["units"],"source_inputs":inputs,
         "unique_archive_matches":sum(i["count"]==1 for i in matches.values()),
         "unmatched":sum(i["count"]==0 for i in matches.values()),
         "nonunique_archive_matches":sum(i["count"]>1 for i in matches.values()),"gages":matches,
         "streamflow_values_read":0,"numpy":np.__version__,"zstandard":zstd.__version__}
    a.out.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")

if __name__=="__main__": main()
