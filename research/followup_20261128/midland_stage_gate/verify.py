import json
from hashlib import sha256
from decimal import Decimal as D
from pathlib import Path
from datetime import datetime

root=Path(__file__).resolve().parent
a=json.loads((root/"NOAA_2020_EXTRACT.json").read_text(),parse_float=D)
raw=(root/"peaks.json").read_bytes()
assert sha256(raw).hexdigest()=="6342b46f72713a689693deb9d4a483a9e2134ad710f890fb05edfec579f2c28e"
p=json.loads(raw)
assert (a["lid"],a["usgsId"],a["stageUnits"],a["flowUnits"])==("MIDM4","04156000","ft","cfs")
assert a["datums"]["vertical"]["value"]==[]
assert a["source_sha256"]=="20bc33cd12ee5f3c18b94ec3204d236c2819e3ccec36401392999ad760cc15ae" and a["response_bytes"]==27806
c=a["selected_crest"]
assert (c["preliminary"],c["olddatum"])==("R",False)
assert len(p["features"])==p["numberReturned"]==2
by_code={}
for f in p["features"]:
    r=f["properties"]
    assert (r["monitoring_location_id"],r["water_year"],r["time"],r["time_of_day"],r["qualifier"])==(
        "USGS-04156000",2020,"2020-05-20","16:30:00+00:00",None)
    assert datetime.fromisoformat(r["time"]+"T"+r["time_of_day"])==datetime.fromisoformat(c["occurredTime"].replace("Z","+00:00"))
    by_code[r["parameter_code"]]=(r["unit_of_measure"], D(r["value"]))
assert by_code=={"00065":("ft",D("35.14")),"00060":("ft^3/s",D("51800"))}
assert (c["stage"],c["flow"])==(D("35.05"),42255)
print("Same site link and listed minute; USGS minus NOAA: stage",
      by_code["00065"][1]-c["stage"],"ft; flow",by_code["00060"][1]-c["flow"],
      "cfs. Historical forecast datum unresolved: no error score.")
