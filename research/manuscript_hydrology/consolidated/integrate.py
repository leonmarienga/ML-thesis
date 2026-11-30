"""Integrate two verified experiments into the pinned prior source."""
from hashlib import sha256
from pathlib import Path
import re
import sys

src, dst = map(Path, sys.argv[1:])
data = src.read_bytes()
if sha256(data).hexdigest() != "375feb11d4c31f40f8c44d3fbc7dc8e3263a5987bfbff7b7c1ab02593331505d":
    raise ValueError("Unexpected prior source")
if src.resolve() == dst.resolve():
    raise ValueError("Do not overwrite the previous edition")
parts = re.split(r"^<!-- ([A-Z]+) -->\n", Path(__file__).with_name("INSERTS.md").read_text(), flags=re.M)
assert not parts[0]
chunks = dict(zip(parts[1::2],parts[2::2],strict=True))
text=data.decode()
for marker, key in [("## Chapter 1 Introduction","TABLES"),("## Chapter 4 Results","METHODS"),
                    ("## Chapter 5 Discussion and limitations","RESULTS"),
                    ("## Chapter 6 Conclusion","DISCUSSION"),("## References","CONCLUSION")]:
    if text.count(marker)!=1: raise ValueError(marker)
    text=text.replace(marker,chunks[key].strip()+"\n\n"+marker)
text=text.replace("Hydrology and logistics evidence revision, 30 November 2026 (research source; not a released review package)",
                  "Consolidated research edition, 30 November 2026 (for academic review, not formal submission)",1)
text=text.rstrip()+"\n\n"+chunks["TRACE"].strip()+"\n"
dst.write_text(text,encoding="utf-8")
