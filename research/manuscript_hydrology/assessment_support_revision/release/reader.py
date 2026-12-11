"""Bind the latest HTML's relative evidence anchors to verified archive members."""
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
from re import compile
from sys import argv
from urllib.parse import unquote,urlsplit

class Scan(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]; self.ids=set(); self.tokens=[]
    def handle_starttag(self,tag,attrs):
        attributes=dict(attrs)
        if "id" in attributes:self.ids.add(attributes["id"])
        if tag=="a" and "href" in attributes:
            self.links.append(attributes["href"])
            attrs=[x for x in attrs if x[0]!="href"]
        self.tokens.append((tag,attrs))
    def handle_endtag(self,tag):self.tokens.append(("/"+tag,))
    def handle_data(self,data):self.tokens.append((data,))
def inspect(html):
    scan=Scan();scan.feed(html);scan.close();return scan
def build(html,root,prior_pins):
    lineage=dict((n,h) for h,n in (l.split("  ",1) for l in prior_pins.read_text().splitlines()))
    root=root.resolve()
    source=html.read_text(encoding="utf-8")
    a=inspect(source)
    links={}
    edition="evidence/research/followup_20261128/manuscript_integrated_arrival/edition/"
    for value in a.links:
        ref=urlsplit(value)
        if ref.scheme or not ref.path:continue
        assert not (ref.query or ref.fragment or ref.netloc)
        if ref.path.startswith("../../../funding_rl/"):
            name="evidence/research/"+ref.path[9:]
        else:
            name=edition+ref.path
        p=(root/name).resolve()
        assert p.is_relative_to(root) and p.is_file(),name
        assert sha256(p.read_bytes()).hexdigest()==lineage[name],name
        links[value]="../"+name
    assert len(links)==22 and sum(x in links for x in a.links)==23
    attrs=compile(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>')
    out=attrs.sub(lambda m:m[0].replace('href="'+m[1]+'"','href="'+links[m[1]]+'"',1) if m[1] in links else m[0],source)
    b=inspect(out)
    assert a.tokens==b.tokens
    assert b.links==[links.get(x,x) for x in a.links]
    assert all(unquote(x[1:]) in b.ids for x in b.links if x.startswith("#"))
    return out
if __name__=="__main__":
    html,root,pins,out=map(Path,argv[1:])
    content=build(html,root,pins)
    with out.open("x",encoding="utf-8") as f:f.write(content)
    print("23 relative links resolved to 22 predecessor-verified targets; internal anchors resolve.")
