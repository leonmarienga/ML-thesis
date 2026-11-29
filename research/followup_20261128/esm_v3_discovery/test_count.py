"""Synthetic contract checks. Does not stand in for the authentic inventory."""
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from query import FIELDS, WINDOWS
from count import main

with TemporaryDirectory() as d:
    root=Path(d)
    for i,(start,end) in enumerate(WINDOWS):
        with (root/f"{start}-{end}.csv").open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=FIELDS,delimiter=";");w.writeheader()
            for k in range(6):
                row=dict.fromkeys(FIELDS,"")
                row.update(esm_event_id=f"E{i}",event_time=f"{start}-02-01 03:04:05",ev_latitude=44,ev_longitude=20,ev_depth_km=10,
                           mw=6,mw_ref="agency",fm_type_code="SS",fm_ref="agency",network_code="ZZ",station_code=f"S{k}",
                           jb_dist=20,source_segment_id_jb_dist="some-fault",preferred_vs30_m_s=300,quality_class="BEST",
                           processing_status="processed",u_channel_code="E",v_channel_code="N",u_azimuth_deg=90,v_azimuth_deg=0)
                w.writerow(row)
                if k==0: w.writerow(row) # ambiguous station excluded
    result=main(root)
    for v in result["provisional_counts"].values():
        assert v==dict(candidate_groups=1,candidate_events=1,unambiguous_station_rows=5,provisional_rows_before_station_dedup=7)
    bad=root/"2021-2024.csv"
    bad.write_text(bad.read_text().replace("event_time;","event_time;u_pga;",1))
    try:
        main(root)
    except ValueError as e:
        assert "unexpected metadata schema" in str(e)
    else:
        raise AssertionError("unexpected target field accepted")
print("Three grouped windows, duplicate exclusion, and closed outcome-header guard: PASS")
