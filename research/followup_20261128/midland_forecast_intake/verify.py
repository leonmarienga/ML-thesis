from datetime import datetime, timezone, timedelta
from pathlib import Path
import re
p=Path(__file__).resolve().parent
rows=(p/"MIDM4_EXCERPT.txt").read_text().splitlines()
assert len(rows)==5 and "FLSDTX" in rows
assert "* Forecast is to crest around 30.6 feet after midnight." in rows
header,=filter(lambda x:x.startswith("WGUS83"),rows)
vtec,=filter(lambda x:x.startswith("/MIDM4."),rows)
body,=filter(lambda x:" EDT " in x,rows)
issue=datetime.strptime(body,"%I%M %p EDT %a %b %d %Y").replace(tzinfo=timezone(timedelta(hours=-4)))
issue=issue.astimezone(timezone.utc)
assert header=="WGUS83 KDTX "+issue.strftime("%d%H%M")
values=re.fullmatch(r"/MIDM4\.3\.ER\.(\d{6}T\d{4}Z)\.(\d{6}T\d{4}Z)\.(\d{6}T\d{4}Z)\.NO/",vtec)
a,b,c=[datetime.strptime(x,"%y%m%dT%H%MZ").replace(tzinfo=timezone.utc) for x in values.groups()]
assert a < issue < b < c
assert issue <= datetime(2020,5,19,18,0,tzinfo=timezone.utc)
selection=(p/"INDEX_SELECTION.txt").read_text()
assert issue.strftime("%Y%m%d%H%M")+"-KDTX-WGUS83-FLSDTX" in selection
assert (b-issue)==timedelta(hours=15,minutes=26)
print("MIDM4 issue",issue.isoformat(),"encoded crest",b.isoformat(),"15h26m lead; no receipt or outcome")
