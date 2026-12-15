"""Verify exact USDA archives and inventory only their station header metadata."""
import hashlib
import io
import json
import math
from pathlib import Path
import re
import sys
from zipfile import ZipFile

PINS = {
    "streamflow.zip": (15805897, "f20861bbf66fa5f4fe10618e4416ee656e72ab343c3c5c89393616811a1532e4"),
    "precipitation_0.zip": (11968737, "4f411d55f8a1e1fa1cc682159105fd2a9e31450bd1185786756e8a86ffcf5eaf"),
}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def station(z, member):
    payload = z.read(member)
    expected = member.rsplit("/", 1)[1].removesuffix(".zip") + ".txt"
    with ZipFile(io.BytesIO(payload)) as nested:
        require(nested.namelist() == [expected], member)
        with nested.open(expected) as raw:
            stream = io.BufferedReader(raw)
            header = []
            while stream.peek(1)[:1] == b"#":
                require(len(header) < 32, "too many header lines")
                header.append(stream.readline(1024).decode("ascii").strip())
    joined = "\n".join(header)
    loc = re.search(r"Location:\s+(\d+)E\s+(\d+)N \(UTM, zone 11\)", joined)
    require(loc and "1.00, written on 07NOV01" in joined
            and "Mountain Standard Time (Greenwich +7)" in joined
            and "represented by '.'" in joined, member)
    return dict(member=member, nested_sha256=hashlib.sha256(payload).hexdigest(),
                utm_zone11=[int(v) for v in loc.groups()],
                period=re.search(r"Period:\s+([^\n]+)", joined).group(1),
                header=header)

def verify(directory):
    for name, (size, digest) in PINS.items():
        path = directory / name
        require(path.stat().st_size == size and hashlib.sha256(path.read_bytes()).hexdigest() == digest, name)
    with ZipFile(directory / "streamflow.zip") as q, ZipFile(directory / "precipitation_0.zip") as p:
        require(len(set(q.namelist())) == len(q.namelist()) and len(set(p.namelist())) == len(p.namelist()), "duplicate member")
        for z, name in [(q, "streamflow"), (p, "precipitation")]:
            require(b"07-November-2001" in z.read(f"{name}/readme.txt"), name)
        outlet = station(q, "streamflow/breakpoint/breakpoint166x76discharge.zip")
        hourly = station(q, "streamflow/hourly/hourly166x76discharge.zip")
        require(outlet["utm_zone11"] == hourly["utm_zone11"] and outlet["period"] == hourly["period"], "flow alignment")
        require(any("Streamflow (m^3 s^-1)" in line for line in outlet["header"]), "discharge units")
        gauges = [station(p, m) for m in p.namelist()
                  if re.fullmatch(r"precipitation/breakpoint/breakpoint\d{3}x\d{2}precipitation\.zip", m)]
        require(len(gauges) == 53, "gauge count")
        gauges.sort(key=lambda g: (math.dist(g["utm_zone11"], outlet["utm_zone11"]), g["member"]))
        nearest = gauges[:3]
        require([g["member"].split("/")[-1][10:16] for g in nearest] == ["166x94", "176x07", "176x14"], "nearest station ids")
        for g in nearest:
            g["outlet_planar_distance_m"] = round(math.dist(g["utm_zone11"], outlet["utm_zone11"]), 3)
        for product in [outlet, hourly, *nearest]:
            product["normalized_header_sha256"] = hashlib.sha256("\n".join(product.pop("header")).encode()).hexdigest()
        return dict(discharge_breakpoint=outlet, discharge_hourly=hourly,
                    precipitation_breakpoint_station_count=len(gauges), nearest_three=nearest,
                    outcome_rows_parsed=0)

if __name__ == "__main__":
    print(json.dumps(verify(Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()), indent=2, sort_keys=True))
