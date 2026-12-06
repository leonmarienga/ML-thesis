"""Export exact NAST1 member bytes and request provenance from a frozen source ledger."""
import csv
import hashlib
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

def sha(b):
    return hashlib.sha256(b).hexdigest()

def main(captures, ledger, outzip, queries):
    captures=Path(captures)
    rows=[json.loads(s) for s in Path(ledger).read_text().splitlines()]
    exact={}
    with Path(queries).open("x",newline="") as output:
        w=csv.writer(output,delimiter="\t",lineterminator="\n")
        w.writerow(["partition","state","sha256","members","keys","url"])
        for r in rows:
            base=captures/r["partition"]
            w.writerow([r["partition"],r["state"],r.get("sha256",""),r.get("members",""),len(r.get("matching_member_keys",[])),base.with_suffix(".url").read_text().strip()])
            if r["state"]!="zip_response" or not r["matching_member_keys"]:
                continue
            b=base.with_suffix(".body").read_bytes()
            assert sha(b)==r["sha256"]
            wanted=set(r["matching_member_keys"])
            found=set()
            with ZipFile(BytesIO(b)) as z:
                for item in z.infolist():
                    payload=z.read(item)
                    key=item.filename+":"+sha(payload)
                    if key in wanted:
                        found.add(key)
                        exact[key]=payload
            assert found==wanted
    with ZipFile(outzip,"x",compression=ZIP_DEFLATED) as z:
        for key,payload in sorted(exact.items()):
            filename,digest=key.split(":")
            zi=ZipInfo(filename.removesuffix(".txt")+"_"+digest+".txt",(2026,12,6,0,0,0))
            zi.compress_type=ZIP_DEFLATED
            z.writestr(zi,payload,compress_type=ZIP_DEFLATED,compresslevel=9)
    print(json.dumps({"keys":len(exact),"sha256":sha(Path(outzip).read_bytes())},sort_keys=True))

if __name__=="__main__":
    main(*sys.argv[1:])
