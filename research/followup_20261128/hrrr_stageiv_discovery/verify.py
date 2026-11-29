"""Verify the narrowly pinned NOAA Helene rainfall discovery; no skill scoring."""
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
from xml.etree import ElementTree

D = Path(__file__).resolve().parent
SPEC = json.loads((D / "DISCOVERY_SPEC.json").read_text())
INPUT = {
    "f24": "3d4520369a8c20dd65ce2339594487f36aadafbe766aeae41f3fa4792633d09c",
    "f48": "bdde18824b2239f63317cdfb1c380cdb9a25d484a293a188393638ba6a5a7519",
    "stage26": "adf8e5837956aa7463f4be4e6fbd16eb5ed707d6463b647d619d68b468d4463d",
    "stage27": "ef727305463d03a393cf072725f4f53eb4b6eb3a4c87ad6af9eb0ec7e266c039",
}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def num(b):
    return int.from_bytes(b, "big")

def tstamp(b):
    return datetime(num(b[:2]), *b[2:7], tzinfo=timezone.utc)

def fmt(x):
    return x.isoformat().replace("+00:00", "Z")

def parse(data):
    require(data[:4] == b"GRIB" and data[6:8] == bytes([0, 2])
            and data[-4:] == b"7777" and num(data[8:16]) == len(data), "Not exactly one meteorological GRIB2 message")
    sections = {}
    i = 16
    while i < len(data)-4:
        length, tag = num(data[i:i+4]), data[i+4]
        require(length >= 5 and i+length <= len(data)-4 and tag not in sections, "Corrupt GRIB section")
        sections[tag] = data[i:i+length]
        i += length
    require(i == len(data)-4 and list(sections) == [1, 3, 4, 5, 6, 7], "Unexpected section ordering")
    ids, grid, p = (sections[x] for x in (1, 3, 4))
    require(num(ids[5:7]) == 7 and ids[19] == 0, "Expected operational US NCEP metadata")
    require(len(p) == 58 and num(p[7:9]) == 8 and p[9:11] == bytes([1, 8])
            and p[17] == 1 and p[22:28] == bytes([1,0,0,0,0,0])
            and p[28] == 255 and p[41] == 1 and num(p[42:46]) in (0, 255)
            and p[46:49] == bytes([1,2,1]), "Expected one surface total precipitation accumulation in hours")
    ref, end = tstamp(ids[12:19]), tstamp(p[34:41])
    hours = num(p[49:53])
    start = ref + timedelta(hours=num(p[18:22]))
    require(start + timedelta(hours=hours) == end, "Accumulation duration inconsistent with valid time")
    return {"reference":ref, "start":start,"end":end, "duration_hours":hours,
            "grid_sha256":sha256(grid).hexdigest(),"grid_template_number":num(grid[12:14]),
            "kind":ids[20], "reference_significance":ids[11], "generating_process":p[13]}

def window(first, last, observed):
    require(first["kind"] == last["kind"] == 1 and observed["kind"] == 0, "Forecast/analysis roles")
    require(first["generating_process"] == last["generating_process"] and first["reference"] == last["reference"]
            and first["start"] == last["start"] == first["reference"]
            and first["grid_sha256"] == last["grid_sha256"], "Not same run or cumulative grid")
    require([first["duration_hours"],last["duration_hours"],observed["duration_hours"]] == [24,48,24], "Not the locked horizons")
    require([fmt(first["reference"]), fmt(first["end"]), fmt(last["end"])] ==
            [SPEC["hrrr_cycle"],SPEC["comparison_start"],SPEC["comparison_end"]], "Not the locked comparison times")
    require((first["end"],last["end"]) == (observed["start"],observed["end"]), "Observed window mismatch")

def load(name):
    p = D / (name+".grb2")
    raw = p.read_bytes()
    require(sha256(raw).hexdigest() == INPUT[name], f"{name}: checksum disagreement")
    direct = parse(raw)
    gdal = json.loads(subprocess.check_output(["gdalinfo","-json",str(p)]))
    meta = gdal["bands"][0]["metadata"][""]
    require(len(gdal["bands"]) == 1 and meta["GRIB_UNIT"] == "[kg/(m^2)]"
            and meta["GRIB_PDS_PDTN"] == "8" and meta["GRIB_SHORT_NAME"] == "0-SFC"
            and int(meta["GRIB_REF_TIME"]) == direct["reference"].timestamp()
            and int(meta["GRIB_VALID_TIME"]) == direct["end"].timestamp(), "Decoder metadata disagreement")
    direct["grid_xy"] = gdal["size"]
    return direct, gdal["bands"][0].get("noDataValue")

def sample(name, header, nodata):
    lon, lat = SPEC["point_wgs84_longitude_latitude"]
    x = ElementTree.fromstring(subprocess.check_output(["gdallocationinfo","-xml","-wgs84",str(D/(name+".grb2")),str(lon),str(lat)]))
    point = int(x.attrib["pixel"]), int(x.attrib["line"])
    value = float(x.findtext("./BandReport/Value"))
    require(all(0 <= i < j for i,j in zip(point, header["grid_xy"]))
            and math.isfinite(value) and value >= 0 and value != nodata, "Invalid rainfall sample")
    return {"cell_zero_based": list(point), "value_mm":value}

def main():
    headers = {n:load(n) for n in INPUT}
    f24,f48,wrong,obs = [headers[n][0] for n in INPUT]
    window(f24,f48,obs)
    try:
        window(f24,f48,wrong)
    except ValueError as error:
        require(str(error) == "Observed window mismatch", "Wrong control failure")
    else:
        raise ValueError("Wrong observation day accepted")
    samples = {n:sample(n,*headers[n]) for n in ("f24","f48","stage27")}
    require(samples["f24"]["cell_zero_based"] == samples["f48"]["cell_zero_based"], "Forecast cell changed")
    val = lambda key: samples[key]["value_mm"]
    accum = val("f48")-val("f24")
    require(accum >= 0, "Negative cumulative difference")
    metas = {n:{k:fmt(v) if isinstance(v,datetime) else v for k,v in h.items()} for n,(h,_) in headers.items()}
    result = {"inputs":INPUT, "headers":metas, "samples":samples, "hours24_forecast_mm":accum,
              "hours24_stage_iv_mm":val("stage27"), "forecast_minus_stage_iv_mm":accum-val("stage27"),
              "preceding_observation_day_rejected":True, "scope":SPEC["scope"],
              "gdal_version":subprocess.check_output(["gdalinfo","--version"],text=True).strip()}
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__ == "__main__":
    main()
