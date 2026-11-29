"""Read only the locked intermediate shoreline vectors from the author's zip."""
import argparse
from io import RawIOBase
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
from urllib.request import urlopen, Request
from zipfile import ZipFile

URL = "https://www.soest.hawaii.edu/pwessel/gshhg/gshhg-shp-2.3.7.zip"
SIZE = 149157845
ETAG = '"8e3f7d5-55205ac34aa40"'
BLOCK = 512*1024
CAP = 24*1024*1024

class RemoteZip(RawIOBase):
    def __init__(self):
        self.at=0
        self.cache={}
        self.bytes=0
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.at
    def seek(self, off, whence=0):
        target = {0:0,1:self.at,2:SIZE}[whence]+off
        if target < 0:
            raise ValueError("Negative ZIP offset")
        self.at=target
        return self.at
    def block(self, n):
        if n not in self.cache:
            start=n*BLOCK
            stop=min(SIZE,start+BLOCK)-1
            if self.bytes+stop-start+1>CAP:
                raise ValueError("Shoreline range budget exceeded")
            req=Request(URL,headers={"Range":f"bytes={start}-{stop}","If-Match":ETAG,"Accept-Encoding":"identity"})
            with urlopen(req,timeout=15) as r:
                if r.status!=206 or r.url!=URL or r.headers.get("Content-Range")!=f"bytes {start}-{stop}/{SIZE}" or r.headers.get("ETag")!=ETAG:
                    raise ValueError("Unexpected coastline archive range/version")
                raw=r.read(stop-start+2)
                if len(raw)!=stop-start+1:
                    raise ValueError("Short/long coastline body")
                self.bytes+=len(raw)
                self.cache[n]=raw
        return self.cache[n]
    def read(self, count=-1):
        stop=SIZE if count<0 else min(SIZE,self.at+count)
        out=[]
        while self.at<stop:
            n,offset=divmod(self.at,BLOCK)
            section=self.block(n)[offset:offset+stop-self.at]
            out.append(section)
            self.at+=len(section)
        return b"".join(out)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    source=RemoteZip()
    a.out.mkdir()
    with ZipFile(source) as z:
        members={}
        for name in z.namelist():
            f=PurePosixPath(name).name
            if re.fullmatch(r"GSHHS_i_L[1-4]\.(shp|shx|dbf|prj)",f):
                if f in members:
                    raise ValueError("Duplicate ZIP member")
                members[f]=name
        mandatory={f"GSHHS_i_L{i}.{ext}" for i in range(1,5) for ext in ("shp","shx","dbf")}
        if not mandatory<=members.keys():
            raise ValueError("Missing mandatory coastline shapefile members")
        receipts={}
        for f,m in sorted(members.items()):
            info=z.getinfo(m)
            if info.file_size>CAP:
                raise ValueError("Oversized ZIP member")
            b=z.read(info)  # zipfile verifies CRC in addition to SHA256 reported here
            (a.out/f).write_bytes(b)
            receipts[f]={"archive_member":m,"bytes":len(b),"crc32":f"{info.CRC:08x}",
                         "sha256":hashlib.sha256(b).hexdigest()}
    print(json.dumps({"url":URL,"archive_bytes":SIZE,"archive_etag":ETAG,
                      "ranges_total_bytes":source.bytes, "input_files":receipts},indent=2,sort_keys=True))
if __name__=="__main__":
    main()
