"""Verify transport witnesses; neither witness counts as a held gauge result."""
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import json
import re
import sys

r=Path(sys.argv[1])
witness="FLWDVN_202609200150.txt"
with ZipFile(r/"FLWDVN_2026092000_2026092100.body") as z:
    assert len(z.namelist())==11 and z.testzip() is None
    b=z.read(witness)
    assert re.search(rb"(?m)^WGUS\d\d KDVN 200150\b",b) and b"FLWDVN" in b.splitlines()
    route_members=len(z.namelist())
assert sha256(b).hexdigest()=="23c6f3464f89cb5d5a91eb9c09fc20a78ae32f6212c87f3300db25e069e744bf"
d=(r/"index-20220315.html").read_bytes()
pids=set(re.findall(rb"pid=(20220315[0-9]{4}-KDVN-[^\x22\s&]+)",d))
assert pids and any(b"-AFDDVN" in p for p in pids) and any(b"-RVDDVN" in p for p in pids)
flw=sorted(p.decode() for p in pids if b"-FLWDVN" in p)
fls=sorted(p.decode() for p in pids if b"-FLSDVN" in p)
assert not (flw or fls)
print(json.dumps({"positive_cross_date":{"member":witness,"member_sha256":sha256(b).hexdigest(),"members":route_members},
    "control_index":{"date":"2022-03-15","IEM_same_archive":True,"html_sha256":sha256(d).hexdigest(),
                     "distinct_KDVN_product_ids":len(pids),"FLW":flw,"FLS":fls},
    "public_receipt_established":False},sort_keys=True))
