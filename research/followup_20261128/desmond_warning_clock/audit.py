"""Bounded exact ODS issue-clock extraction and documentary arithmetic."""
from collections import Counter
from datetime import datetime,date
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import io
import json
from pathlib import Path
from xml.etree import ElementTree as E
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
ARCHIVE_HASH="4ffd560a948b3fb2d1026d928208f2a79ba991c0f82852112f83b1bca93a0dda"
TAB="{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
OFF="{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
CODES={"011WAFLE","011FWFNC3C","011FWFNC3D"}
START,END=date(2015,12,3),date(2015,12,10)

def ods(path):
    assert sha256(path.read_bytes()).hexdigest()==ARCHIVE_HASH
    with ZipFile(path) as pack:
        f=[x for x in pack.namelist() if x.endswith(".ods")]
        assert len(f)==1
        with ZipFile(io.BytesIO(pack.read(f[0]))) as wb:
            assert wb.getinfo("content.xml").file_size==65481048
            with wb.open("content.xml") as xml:
                out=[]
                header=False
                for _,el in E.iterparse(xml,events=("end",)):
                    if el.tag!=TAB+"table-row":
                        continue
                    cells=list(el)
                    cols=["".join(c.itertext()).strip() for c in cells[:5]]
                    if not header:
                        assert cols==["DATE","AREA","CODE","WARNING / ALERT AREA NAME","TYPE"]
                        header=True
                    if len(cols)>=5 and cols[2] in CODES:
                        stamp=datetime.fromisoformat(cells[0].attrib[OFF+"date-value"])
                        assert stamp.tzinfo is None and stamp.strftime("%d/%m/%Y")==cols[0]
                        if START<=stamp.date()<END:
                            out.append(dict(area_code=cols[2],kind=cols[4],displayed_date=cols[0],
                                            ods_local_clock=stamp.isoformat()))
                    el.clear()
    assert len(out)==7 and len({(o["area_code"],o["kind"],o["ods_local_clock"]) for o in out})==7
    assert Counter(o["area_code"] for o in out)=={"011WAFLE":3,"011FWFNC3C":2,"011FWFNC3D":2}
    return out

def summarize(rows):
    local_levels={"011FWFNC3C":"2015-12-05T17:45:00","011FWFNC3D":"2015-12-06T00:15:00"}
    byarea={k:dict(threshold_reported_to_minute=v) for k,v in local_levels.items()}
    for x in rows:
        if x["area_code"] in byarea:
            a=x["area_code"]; t=x["ods_local_clock"]
            delta=datetime.fromisoformat(local_levels[a])-datetime.fromisoformat(t)
            byarea[a][x["kind"]+"_seconds_to_printed_minute_anchor"]=int(delta.total_seconds())
    endpoints={"011FWFNC3C":[72,201,145,56],"011FWFNC3D":[1887,3421,2488,933]}
    contact={}
    for code,(reg,total,yes,no) in endpoints.items():
        assert yes+no==total
        contact[code]=dict(registered_customers=reg,endpoints=total,success=yes,unsuccessful=no,
                           success_share_exact=str(Fraction(yes,total)))
    peaks=[("Carlisle investigation","7.8","2015-12-06T09:15:00"),
           ("Environment Agency station scale","7.648","2015-12-06T09:30:00")]
    assert Decimal(peaks[0][1])-Decimal(peaks[1][1])==Decimal("0.152")
    return {"archive_rows":rows, "areas":byarea,"contact_counts":contact,
            "date_window":"2015-12-03 to 2015-12-09 local inclusive",
            "clock_zone_note":"ODS has no offset; UK civil time equals UTC in this December window.",
            "physical_peak_references_m":peaks,"peak_reference_difference_m":"0.152",
            "verified_individual_receipt_times":None,"verified_individual_action":None}
if __name__=="__main__":
    print(json.dumps(summarize(ods(ROOT/"warnings.zip")),indent=2,sort_keys=True))
