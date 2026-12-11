from hashlib import sha256
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

out=Path(sys.argv[1])
files=[Path(k) for k in ("Thesis_Record_Range.docx","Thesis_Record_Range.pdf","FORMAT.json")]
intro=("Record Identity and Measurement Range, review proof, 11 December 2026.\n"
       "Open Thesis_Record_Range.pdf for the 84-page A4 proof or the DOCX to edit.\n"
       "This compact proof includes the manuscript only, not the demos or reproduction notebook.\n"
       "The separate 80-page full research package remains available and unchanged.\n"
       "This is not a university submission.\n").encode()
data={p.name:p.read_bytes() for p in files}
data["READ_FIRST.txt"]=intro
data["SHA256SUMS"]="".join(sha256(v).hexdigest()+"  "+k+"\n" for k,v in sorted(data.items())).encode()
with ZipFile(out,"x",compression=ZIP_DEFLATED,compresslevel=9) as z:
    for k,v in sorted(data.items()):
        info=ZipInfo(k,(2026,12,11,0,0,0))
        info.compress_type=ZIP_DEFLATED
        info.external_attr=0o100644<<16
        z.writestr(info,v,compress_type=ZIP_DEFLATED,compresslevel=9)
