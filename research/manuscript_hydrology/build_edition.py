"""Build the optional hydrology/logistics edition from the exact funding source."""
from hashlib import sha256
from pathlib import Path
import re
import sys

base, out = (Path(p) for p in sys.argv[1:])
raw = base.read_bytes()
if sha256(raw).hexdigest() != "078369bddb98879ea271579a22f49ec4c2d8342f991b1d9d116c3ad68b128447":
    raise SystemExit("Expected the exact pinned funding research edition")
text = raw.decode()
sections = re.split(r"^<!-- ([A-Z]+) -->\n",
    Path(__file__).with_name("MANUSCRIPT_INSERTS.md").read_text(encoding="utf-8"), flags=re.M)
assert len(sections) == 11 and not sections[0]
chunks = {key: value.strip()+"\n\n" for key,value in zip(sections[1::2],sections[2::2])}
def insert(marker,payload):
    global text
    if text.count(marker) != 1:
        raise ValueError(marker)
    text = text.replace(marker,payload+marker)
insert("## List of figures","- [Appendix J Hydrology and road evidence chain](#appendix-j-hydrology-and-road-evidence-chain)\n\n")
insert("## Chapter 1 Introduction","- **T20.** Retrospective streamflow and persistence on common episode support\n\n")
for target,key in [("## Chapter 4 Results","METHODS"),("## Chapter 5 Discussion and limitations","RESULTS"),("## Chapter 6 Conclusion","DISCUSSION"),("## References","CONCLUSION")]:
    insert(target,chunks[key])
text=text.rstrip()+"\n\n"+chunks["APPENDIX"].rstrip()+"\n"
text=text.replace("Optional research source edition, 30 November 2026 (not the fixed supervisor copy)",
    "Optional hydrology and logistics research edition, 30 November 2026 (not the fixed supervisor copy)",1)
out.write_bytes(text.encode())
