"""Verify staged dependencies and build the integrated optional review preview."""
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
from subprocess import run
import sys
from urllib.parse import unquote

class Parsed(HTMLParser):
    def __init__(self):
        super().__init__()
        self.counts=Counter()
        self.ids=Counter()
        self.links=[]
        self.images=[]
        self.open_math=0
    def handle_starttag(self,tag,pairs):
        d=dict(pairs)
        self.counts[tag]+=1
        if "id" in d: self.ids[d["id"]]+=1
        if tag=="a" and "href" in d: self.links.append(d["href"])
        if tag=="img": self.images.append((d.get("src",""),d.get("alt","")))
        if tag=="math": self.open_math+=1
    def handle_endtag(self,tag):
        if tag=="math":self.open_math-=1
    def handle_data(self,data):
        if self.open_math: assert "$" not in data, "Currency rendered as math"

def main():
    repo, src, target=map(lambda s:Path(s).resolve(),sys.argv[1:])
    identity="3e9ee6191d38e990d0e5f08b34620bb1a9853641d06c481958b1b65956d2c0a3"
    assert sha256(src.read_bytes()).hexdigest()==identity
    process=run(["pandoc","--from=markdown-tex_math_dollars+tex_math_single_backslash+gfm_auto_identifiers",
        "--to=html5","--mathml","--standalone","--embed-resources","--include-in-header",str(Path(__file__).with_name("review-style.html").resolve()),
        "--metadata","pagetitle=Disaster Relief Decision Support: Hydrology and Logistics Review",src.name],cwd=src.parent,capture_output=True,check=True)
    assert not process.stderr,process.stderr.decode()
    h=Parsed()
    html=process.stdout.decode()
    h.feed(html)
    local=set()
    assert all(k==1 for k in h.ids.values())
    for link in h.links:
        if link.startswith(("https:","http:","mailto:")):continue
        path,sep,frag=link.partition("#")
        if not path:
            assert sep and unquote(frag) in h.ids,link
            continue
        resolved=(src.parent/unquote(path)).resolve()
        assert repo in resolved.parents and resolved.is_file(),link
        local.add(str(resolved.relative_to(repo)))
    assert len(local)==22,len(local)
    assert h.counts["svg"]==9 and len(h.images)==2 and all(u.startswith("data:image/") and t for u,t in h.images)
    assert h.counts["math"]==106 and h.counts["table"]==19
    for s in ["91.01%","$32.179M","344.17","4,873.53","421.92","Hydrology and road evidence chain"]:
        assert s in html,s
    target.write_bytes(process.stdout)
    print(json.dumps({"source_sha256":identity,"html_sha256":sha256(process.stdout).hexdigest(),
        "local_html_evidence_targets":len(local),"svg":9,"png":2,"mathml":106,"tables":19,
        "broken_fragment_links":0},indent=2,sort_keys=True))
if __name__=="__main__":main()
