#!/usr/bin/env python3
"""Check archived NHC Dorian example, not DOE release or observed conditions."""
import hashlib,json,re,sys
from pathlib import Path
from lxml.html import fromstring

p=Path(sys.argv[1]); rows=[]
stem="https://prod-west-nhc.woc.noaa.gov/archive/2019/"
i=p/"DORIAN.shtml"
index=fromstring(i.read_bytes())
for suffix,clock,correction in [("public_a.016",1200,True),("public.017",1500,False),
                                 ("fstadv.017",1500,True),("public_a.017",1800,False)]:
    name=f"al052019.{suffix}.shtml"
    assert any(f"/archive/2019/al05/{name}" in v for v in index.xpath("//a/@href"))
    b=(p/name).read_bytes()
    texts=fromstring(b).xpath("//pre")
    assert len(texts)==1
    t=texts[0].text_content().upper()
    assert f"{clock:04d} UTC" in t and ("CORRECTED" in t)==correction
    if suffix=="public.017":
        warning,rest=t.split("A HURRICANE WARNING IS IN EFFECT FOR",1)[1].split("A HURRICANE WATCH IS IN EFFECT FOR",1)
        assert all(s in warning for s in ("VIEQUES AND CULEBRA","U.S. VIRGIN ISLANDS","BRITISH VIRGIN ISLANDS"))
        w,ts=rest.split("A TROPICAL STORM WARNING IS IN EFFECT FOR",1)
        assert "PUERTO RICO" in w and "PUERTO RICO" in ts.split("A TROPICAL STORM WATCH",1)[0]
    rows.append(dict(product=suffix,nominal_utc=f"2019-08-28T{clock//100:02d}:{clock%100:02d}Z",
                     corrected_label=correction,url=stem+"al05/"+name,sha256=hashlib.sha256(b).hexdigest()))
print(json.dumps(dict(archive_url=stem+i.name,archive_sha256=hashlib.sha256(i.read_bytes()).hexdigest(),products=rows),indent=2))
