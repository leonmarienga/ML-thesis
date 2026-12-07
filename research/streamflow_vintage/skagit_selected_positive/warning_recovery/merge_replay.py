"""Offline overlay: change exactly three formerly failed captures, retain the ZIP originals."""
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
from zipfile import ZipFile

prior,overlay,out=map(Path,sys.argv[1:])
old=json.loads((prior/"INDEX.json").read_bytes())
new=json.loads((overlay/"INDEX.json").read_bytes())
gaps={r["partition"] for r in old if r["status"]=="invalid"}
assert gaps=={"FLWSEW_2021111600_2021111700","FLWSEW_2021111800_2021111900","FLWSEW_2021111900_2021112000"}
assert len(new)==len(gaps)
by_id={r["partition"]:r for r in new}
assert set(by_id)==gaps
shutil.copytree(prior,out)
for i,record in enumerate(old):
    part=record["partition"]
    if part not in gaps:
        continue
    success=by_id[part]
    assert success["url"]==record["url"] and success["parent"] is None
    assert success["status"]=="ok" and success["http_status"]==200 and success["curl_exit"]==0
    for k in ("body","headers","url"):
        file=overlay/f"{part}.{k}"
        raw=file.read_bytes()
        if k=="url":
            assert raw.decode("ascii").strip()==record["url"] and raw==(prior/file.name).read_bytes()
        else:
            assert sha256(raw).hexdigest()==success[k+"_sha256"]
        (out/file.name).write_bytes(raw)
    with ZipFile(out/(part+".body")) as z:
        assert z.testzip() is None and len(z.infolist())==success["members"]<100
    old[i]=success
(out/"INDEX.json").write_text(json.dumps(old,indent=2,sort_keys=True)+"\n")
print(json.dumps({"retained_prior_partitions":len(old)-len(gaps),"exact_recovery_overlays":len(gaps),"stage_read":False}))
