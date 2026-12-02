"""Retrieve only the two pinned public copies; emit a metadata-only receipt."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from urllib.request import urlopen, Request
from pathlib import Path
import json
import sys

PRODUCT="MultiSensor_QPE_24H_Pass2"
NAME=PRODUCT+"_00.00_20240711-120000.grib2.gz"
SIZE=4_123_690
PIN="a6261113e0ea463835379709e8745f4258b4b63a4e778927d51af44947058155"
TARGETS={
 "noaa":("https://noaa-mrms-pds.s3.amazonaws.com/CONUS/"+PRODUCT+"_00.00/20240711/MRMS_"+NAME,
         '"5e4116b9dfb21e878ed091d5c60d0ee5"',"Thu, 11 Jul 2024 12:58:35 GMT"),
 "iem":("https://mtarchive.geol.iastate.edu/2024/07/11/mrms/ncep/"+PRODUCT+"/"+NAME,
        '"3eec2a-61cf853d1ba40"',"Thu, 11 Jul 2024 12:59:03 GMT")
}
def main(out):
    def job(item):
        k,(url,etag,modified)=item
        with urlopen(Request(url,headers={"If-Match":etag,"Accept-Encoding":"identity",
                                         "User-Agent":"thesis-archive-admission/1"}),timeout=40) as r:
            if (r.url,r.status,r.headers.get("ETag"),r.headers.get("Last-Modified"),
                r.headers.get("Content-Length")) != (url,200,etag,modified,str(SIZE)):
                raise ValueError("redirect, size or archive identity changed: "+k)
            body=r.read(SIZE+1)
        if len(body)!=SIZE or sha256(body).hexdigest()!=PIN:
            raise ValueError("unexpected data: "+k)
        with (out/(k+".gz")).open("xb") as f:
            f.write(body)
        return k, dict(url=url,status=200,etag=etag,archive_last_modified=modified,bytes=SIZE,sha256=PIN)
    with ThreadPoolExecutor(max_workers=2) as pool:
        print(json.dumps(dict(pool.map(job,TARGETS.items())),indent=2,sort_keys=True))

if __name__=="__main__":
    out=Path(sys.argv[1]);out.mkdir()
    main(out)
