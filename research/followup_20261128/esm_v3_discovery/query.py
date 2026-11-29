"""Construct metadata inventory URLs with an explicit allowlist and no PGA fields."""
import urllib.parse
FIELDS = """esm_event_id event_time usgs_event_id ev_nation_code ev_latitude ev_longitude ev_depth_km mw mw_ref fm_type_code fm_ref
network_code station_code location_code channel_code source_segment_id_jb_dist jb_dist sensor_depth_m proximity vs30_m_s vs30_meas_type
preferred_vs30_m_s u_channel_code v_channel_code u_inclination_deg v_inclination_deg u_azimuth_deg v_azimuth_deg processing_status quality_class late_triggered_event_01""".split()
WINDOWS = [(2000, 2017), (2018, 2020), (2021, 2024)]
def url(first, last):
    q = {"starttime":f"{first}-01-01T00:00:00","endtime":f"{last}-12-31T23:59:59","include-fields":",".join(FIELDS),
         "quality-class":"BEST,GOOD","processing-type":"MP,AP,MB","late-triggered":"ALL","include-pulse-like":"0,1,2,3,4,9"}
    return "https://esm-db.eu/esmws/flatfile/1/query?" + urllib.parse.urlencode(q)
if __name__ == "__main__":
    for first,last in WINDOWS:
        print(f"{first}-{last}",url(first,last))
