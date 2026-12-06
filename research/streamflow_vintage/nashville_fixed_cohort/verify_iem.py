"""Independent replay of retained warning bytes against the fixed partition plan."""
import csv
from collections import Counter
from datetime import datetime as DT, timedelta
import hashlib
from io import BytesIO
import json
from pathlib import Path
import re
import sys
from zipfile import ZipFile

def main(root, state):
    with Path(__file__).with_name("REQUEST_PLAN.tsv").open() as f:
        plan = [r for r in csv.DictReader(f, delimiter="\t") if r["archive"] == "IEM"]
    expected = set()
    for entry in plan:
        a, b = [DT.fromisoformat(entry[k]).replace(tzinfo=None) for k in ["start_utc", "end_utc"]]
        expected.update((entry["entity"].split("/")[0], a + timedelta(hours=i))
                        for i in range(int((b-a).total_seconds())//3600))
    filled, seen = set(), set()
    kept = 0
    ledger = {}
    responses = [json.loads(s) for s in Path(state).read_text().splitlines()]
    assert len(responses) == len({r["partition"] for r in responses})
    for row in responses:
        kind, s, e = row["partition"].split("_")
        lo, hi = [DT.strptime(x, "%Y%m%d%H") for x in [s, e]]
        req = {(kind, lo+timedelta(hours=i)) for i in range(int((hi-lo).total_seconds())//3600)}
        assert req and req <= expected
        if row["state"] not in {"zip_response", "capped"}:
            continue
        base = Path(root)/row["partition"]
        raw = base.with_suffix(".body").read_bytes()
        assert row["sha256"] == hashlib.sha256(raw).hexdigest()
        header = base.with_suffix(".headers").read_bytes().splitlines()
        assert any(re.match(rb"HTTP/(?:1\.1|2) 200(?:\s|$)", line) for line in header)
        with ZipFile(BytesIO(raw)) as z:
            records = z.infolist()
            assert len(records) == row["members"]
            assert z.testzip() is None
            if row["state"]=="capped":
                assert len(records) >= 100
                continue
            assert len(records) < 100 and not req & filled
            filled |= req
            matched = []
            trailing = 0
            for item in records:
                pil, stamp = item.filename.removesuffix(".txt").split("_")
                assert pil == kind and item.filename.endswith(".txt")
                authored = DT.strptime(stamp, "%Y%m%d%H%M")
                assert lo <= authored <= hi
                if authored == hi:
                    trailing += 1
                    continue
                payload = z.read(item)
                digest = hashlib.sha256(payload).hexdigest()
                kept += 1
                seen.add((item.filename,digest))
                sections = payload.split(b"$$")
                bodies = [section for section in sections if any(
                    line.startswith(b"/NAST1.") for line in section.splitlines())]
                if not bodies:
                    continue
                matched.append(item.filename+":"+digest)
                header_stamp = authored.strftime("%d%H%M").encode()
                header_ok = re.search(rb"(?m)^WGUS[0-9]{2} KOHX "+header_stamp+rb"(?:\s|$)",payload) is not None
                shapes = []
                for section in bodies:
                    p = re.findall(rb"/O\.([A-Z]{3})\.KOHX\.FL\.([AWY])\.(\d{4})\.", section)
                    h = re.findall(rb"(?m)^/NAST1\.[^\r\n]+", section)
                    shapes.append({"p_vtec": [[j.decode() for j in x] for x in p],
                                   "h_vtec": [x.decode("ascii",errors="replace") for x in h]})
                ledger[item.filename+":"+digest]={"authored_from_archive":authored.isoformat()+"Z",
                    "authored_header_agrees":header_ok,"matched_segments":shapes}
            assert trailing==row["boundary_duplicates"]
            assert sorted(matched)==sorted(row["matching_member_keys"])
    result={"planned_product_hours":len(expected),"captured_product_hours":len(filled),
            "by_state":dict(Counter(r["state"] for r in responses)),
            "all_member_entries":kept,"distinct_member_identities":len(seen),
            "gauge_candidates":ledger,"stage_used":False,"source_receipt_established":False}
    print(json.dumps(result,sort_keys=True,indent=2))
if __name__=="__main__":
    main(sys.argv[1],sys.argv[2])
