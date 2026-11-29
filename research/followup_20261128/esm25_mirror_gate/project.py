"""Buffer the public response, hash exact bytes, and emit allowlisted cells only."""
import csv
import hashlib
import json
import os
import sys
from pathlib import Path

LENGTH=385164979
HEADER_HASH="69467a8c62e3d491b48bb3530abb22764090860c5dee4956aaa642b5f1a8b279"
FIELDS="""source_esm_id source_esm_origin_time source_usgs_id source_latitude_deg source_longitude_deg source_depth_km
source_magnitude_mw source_magnitude_mw_ref source_fm_type_code source_fm_ref source_fault_name source_segment_id source_segment_geometry_ref
station_network_code station_code station_location_code station_channel_code station_sensor_depth_m station_preferred_vs30_mps station_vs30_mps
trace_u_channel_code trace_u_azimuth_deg trace_u_inclination_deg trace_v_channel_code trace_v_azimuth_deg trace_v_inclination_deg
trace_w_channel_code trace_w_inclination_deg trace_processing_status trace_processing_type path_jb_dist_km""".split()
def extract(src, path, length=LENGTH, header_hash=HEADER_HASH):
    digest=hashlib.sha256()
    total=0
    def source():
        nonlocal total
        for line in src:
            total+=len(line)
            if total>length:
                raise ValueError("response exceeded selected revision length")
            digest.update(line)
            yield line.decode("utf-8-sig" if total==len(line) else "utf-8")
    partial=path.with_suffix(".partial")
    try:
        it=source()
        first=next(it)
        if hashlib.sha256(first.encode()).hexdigest()!=header_hash:
            raise ValueError("revision schema hash changed")
        header=next(csv.reader([first]))
        if len(set(header))!=len(header):
            raise ValueError("duplicate column")
        positions=[header.index(name) for name in FIELDS]
        n=0
        with partial.open("x",newline="") as out:
            w=csv.writer(out)
            w.writerow(FIELDS)
            for row in csv.reader(it):
                if len(row)!=len(header):
                    raise ValueError("malformed source row")
                w.writerow(row[i] for i in positions)
                n+=1
        if total!=length or not n:
            raise ValueError("incomplete source")
        os.replace(partial,path)
        return {"bytes":total,"n_records":n,"source_sha256":digest.hexdigest(),"header_sha256":header_hash,"projected_sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
    finally:
        partial.unlink(missing_ok=True)

if __name__=="__main__":
    print(json.dumps(extract(sys.stdin.buffer,Path(sys.argv[1])),indent=2))
