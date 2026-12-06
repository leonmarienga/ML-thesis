"""Authentication/anchor replay for exact public audit and declaration captures."""
from hashlib import sha256
from pathlib import Path
import json,re,subprocess,sys

root=Path(sys.argv[1])
own=Path(__file__).resolve().parent
pins={}
for line in (own/"UPSTREAM_SHA256SUMS").read_text().splitlines():
    sha,name=line.split()
    pins[name]=sha
assert set(pins)=={"senate.pdf","house.htm","georgia.htm","floodrule.pdf","georgia-oct.htm"}
texts={}
for name,sha in pins.items():
    p=root/name
    if sha256(p.read_bytes()).hexdigest()!=sha:
        raise ValueError("original identity mismatch: "+name)
    text=subprocess.check_output(["pdftotext","-raw",str(p),"-"],text=True) if p.suffix==".pdf" else p.read_text(encoding="utf-8")
    texts[name]=re.sub(r"\s+"," ",text).strip().replace("–","-").replace("’","'")
a=texts["house.htm"]
body=a[a.index("Mission assignments FEMA often"):a.index("Small projects The Stafford Act")]
for term in ("$254,000","between $2 million and $8 million","does not know whether the regional offices have collected","187 mission assignments were still open","$143 million"):
    assert term in body
assert not re.search(r"\b10(33|41|42)\b",body)
assert all(s in a for s in ("Number H-16-95 (July 1995)","Id., p. 69.","Id., p. 71.","$103 million was granted under small projects"))
s=texts["senate.pdf"]
assert "AUDIT OF FEMA'S DISASTER RELIEF FUND" in s and "FEMA does not have a system to ensure that the States' cost sharing requirements are satisfied" in s
assert "FEMA-1033-DR), dated July 7, 1994" in texts["georgia.htm"]
assert "FEMA-1042-DR), dated October 19, 1994" in texts["georgia-oct.htm"]
assert "high winds and tornadoes on October 1, 1994" in texts["georgia-oct.htm"]
f=texts["floodrule.pdf"]
assert "FEMA-1041-DR, Texas—declared October 18, 1994" in f and "FEMA-1042-DR, Georgia— declared October 19, 1994" in f
print(json.dumps(dict(source_captures=len(pins), audit_locator="H-16-95", state_share_citation_page=69, pooled_closeout_citation_page=71,
   state_share_classified_as_context_only=True, account_collection_confirmed=False, declaration_number_in_house_assignment_passage=False,
   declaration_discovery=["GA-1033","TX-1041","GA-1042"], signed_net_outcomes_admitted=0),sort_keys=True))
