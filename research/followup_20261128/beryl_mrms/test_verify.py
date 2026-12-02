"""Mutation fixtures for metadata rejection, not meteorological evidence."""
import sys
from pathlib import Path
from verify import parse, unpack

p=Path(__file__).parent
b=unpack(Path(sys.argv[1]) if len(sys.argv)>1 else p/"noaa.gz")
assert parse(b)["native_encoded_interval"] is None
j=16; offsets={}
while j<len(b)-4:
    offsets[b[j+4]]=j
    j+=int.from_bytes(b[j:j+4],"big")
cases=[("discipline",6,0),("wrong hour",offsets[1]+16,13),
       ("other parameter",offsets[4]+10,42),("other template",offsets[4]+8,8),
       ("wrong grid shape",offsets[3]+33,89),("bitmap present",offsets[6]+5,0),
       ("trailing marker",len(b)-1,0)]
for label,i,new in cases:
    assert b[i]!=new,label
    mutated=b[:i]+bytes([new])+b[i+1:]
    try: parse(mutated)
    except ValueError: continue
    sys.exit("incorrectly accepted: "+label)
print(f"{len(cases)} metadata mutations rejected; original metadata accepted at limited scope.")
