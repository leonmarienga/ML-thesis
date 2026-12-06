"""Scan daily IEM query objects by member identity, never by filename alone."""
import hashlib,re,sys,csv
from pathlib import Path
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
def sha(b):return hashlib.sha256(b).hexdigest()
rows=[]
out=Path(sys.argv[1])
with ZipFile(out,"x",ZIP_DEFLATED) as result:
    for path in sorted(Path("partitions").glob("*.zip")):
        with ZipFile(path) as original:
            members=original.infolist()
            assert 0<len(members)<100
            names=set()
            matched=0
            for m in members:
                assert re.fullmatch(r"(FLSOHX|FLWOHX)_\d{12}\.txt",m.filename)
                assert m.filename[13:15]==path.stem[-2:],(path,m.filename)
                b=original.read(m)
                names.add(m.filename)
                if not re.search(rb"(?m)^/NAST1\.",b):continue
                matched+=1
                name=f"{m.filename[:-4]}_{sha(b)[:12]}.txt"
                assert name not in result.namelist()
                info=ZipInfo(name,(2026,12,6,0,0,0))
                info.compress_type=ZIP_DEFLATED
                result.writestr(info,b,compresslevel=9)
            rows.append((path.name,len(members),len(names),matched,sha(path.read_bytes()),path.with_suffix(".url").read_text().strip()))
outcsv=csv.writer(sys.stdout,lineterminator="\n")
outcsv.writerow(("partition","members","distinct_filenames","nast1_members","sha256","request"))
outcsv.writerows(rows)
