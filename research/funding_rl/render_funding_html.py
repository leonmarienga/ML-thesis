"""Render the funding source to offline HTML; audit currency, MathML, figures and links."""
import argparse
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
import tempfile

from verify_funding_edition import MANUSCRIPT, SOURCE_SHA, hashfile, need


CSS="""<style>
html { line-height: 1.58; background: #f4f6fa; color: #192337; }
body { background: white; max-width: 70rem; padding: 3rem clamp(1rem,5vw,4rem); }
p, li { overflow-wrap: anywhere; }
h2, h3, h4 { line-height: 1.2; color: #132a4a; }
svg, img { max-width: 100%; height: auto; }
table { font-variant-numeric: tabular-nums; margin: 1.3rem 0; }
th, td { padding: .35em .5em; }
math[display=block] { max-width: 100%; overflow: auto; padding: .2rem 0; }
a { text-underline-offset: .15em; }
@media screen { table { display: block; overflow-x: auto; } }
@media print {
@page { size: A4; margin: 20mm; }
html, body { background: white; padding: 0; margin: 0; font-size: 10pt; color: #111; max-width: none; }
p { widows: 3; orphans: 3; }
h2, h3, h4 { break-after: avoid; }
img, svg, tr { break-inside: avoid; }
thead { display: table-header-group; }
}
</style>"""


class Parse(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags=Counter(); self.ids=Counter(); self.href=[]; self.image=[]; self.money_math=0
        self.inmath=0
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        self.tags[t]+=1
        if "id" in a:
            self.ids[a["id"]]+=1
        if t=="a" and "href" in a:
            self.href.append(a["href"])
        elif t=="img":
            self.image.append((a.get("src",""),a.get("alt","")))
        elif t=="math":
            self.inmath+=1
    def handle_endtag(self,t):
        if t=="math":
            self.inmath-=1
    def handle_data(self,t):
        if self.inmath and "$" in t:
            self.money_math+=1


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("repo",type=Path)
    opts=p.parse_args()
    root=opts.repo.resolve()
    ed=root/MANUSCRIPT
    src=ed/"THESIS_RESEARCH_FUNDING_EDITION.md"
    need(hashfile(src)==SOURCE_SHA,"Source identity")
    target=ed/"Funding_Research_Preview.html"
    # Don't add tex_math_dollars: adjacent currency amounts would be parsed as equations.
    with tempfile.TemporaryDirectory() as temp:
        css=Path(temp)/"funding_style.html"
        css.write_text(CSS+"\n")
        args=["pandoc","--from=markdown-tex_math_dollars+tex_math_single_backslash+gfm_auto_identifiers",
              "--to=html5","--mathml","--standalone","--embed-resources","--include-in-header",str(css),
              "--metadata","pagetitle=Disaster Relief Decision Support: Optional Research Edition",src.name]
        out=subprocess.run(args,capture_output=True,check=True,cwd=ed)
    need(not out.stderr.strip(),"Pandoc warnings: "+out.stderr.decode())
    s=out.stdout.decode()
    h=Parse(); h.feed(s)
    need(all(v==1 for v in h.ids.values()) and all(x[1:] in h.ids for x in h.href if x.startswith("#")),"Anchor integrity")
    need(h.tags["svg"]==9 and len(h.image)==2 and all(u.startswith("data:image/") and alt for u,alt in h.image),"Image integrity")
    need(h.tags["math"]==106 and not h.money_math,"MathML conversion")
    need(h.tags["table"]==18 and "$0 to &lt;$100K" in s and "$32.179M" in s,"Table or currency rendering")
    for link in [x for x in h.href if not x.startswith(("http://","https://","mailto:","#"))]:
        q=(ed/link.split("#",1)[0]).resolve()
        need(root in q.parents and q.is_file(),"Local HTML evidence link: "+link)
    target.write_bytes(out.stdout)
    print(json.dumps({"pandoc":subprocess.run(["pandoc","--version"],capture_output=True,text=True,check=True).stdout.splitlines()[0],
                      "html_sha256":hashfile(target),"tables":18,"inline_svgs":9,"embedded_pngs":2,
                      "mathml_nodes":106,"unresolved_anchors":0,
                      "scope":"HTML generation and structural check only; no browser/print or EUL-format certification."},indent=2,sort_keys=True))


if __name__=="__main__":
    main()
