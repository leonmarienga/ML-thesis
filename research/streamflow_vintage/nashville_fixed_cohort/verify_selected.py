"""Clean replay of exact selected products without broader IEM source responses."""
from collections import Counter
import json
from hashlib import sha256
import re
import sys
from zipfile import ZipFile

def main(check, selected):
    j=json.load(open(check))
    expected=j["gauge_candidates"]
    matched=set()
    actions=Counter()
    for zpath in [selected]:
        with ZipFile(zpath) as z:
            assert len(z.infolist())==len(expected)
            for f in z.infolist():
                product,stamp,digest=f.filename.removesuffix(".txt").split("_")
                b=z.read(f)
                assert sha256(b).hexdigest()==digest
                key=product+"_"+stamp+".txt:"+digest
                assert key in expected and key not in matched
                matched.add(key)
                groups=[]
                for segment in b.decode("ascii",errors="replace").split("$$"):
                    lines=segment.splitlines()
                    h=[s for s in lines if s.startswith("/NAST1.")]
                    if not h:
                        continue
                    codes=[]
                    for m in re.finditer(r"/O\.([^./]+)\.KOHX\.FL\.([AWY])\.(\d{4})\.",segment):
                        codes.append(list(m.groups()))
                        actions[m[1]]+=1
                    groups.append({"h_vtec":h,"p_vtec":codes})
                assert groups==expected[key]["matched_segments"]
                header=re.search(r"(?m)^WGUS\d{2} KOHX "+stamp[6:]+r"\b",b.decode("ascii",errors="replace"))
                assert bool(header)==expected[key]["authored_header_agrees"]
    assert matched==set(expected)
    print(json.dumps(dict(keys=len(matched),actions=dict(actions)),sort_keys=True))
if __name__=="__main__":
    main(*sys.argv[1:])
