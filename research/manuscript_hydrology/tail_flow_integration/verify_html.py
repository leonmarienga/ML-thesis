"""Check structure and pinned insert citations in a Pandoc GFM HTML preview."""
import re
from pathlib import Path
from html.parser import HTMLParser
class Extract(HTMLParser):
    def __init__(self):
        super().__init__()
        self.headings=[];self.links=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag in ("h2","h3"):self.headings.append(d.get("id"))
        if tag=="a":self.links.append(d.get("href"))
a=Extract();a.feed(Path("manuscript-preview.html").read_text())
assert sum(x and x.startswith("chapter-") for x in a.headings)==6
prefixes=("338-","339-","439-","529-")
assert all(sum(x and x.startswith(p) for x in a.headings)==1 for p in prefixes)
urls=[url for fn in ("03-methods.md","04-results.md","05-discussion.md")
      for url in re.findall(r"\]\((https://[^)]+)\)",Path(fn).read_text())]
assert len(urls)==4
for url in set(urls):
    assert a.links.count(url)>=urls.count(url)
print("Six chapters, four new heading IDs, and four pinned evidence-link occurrences verified in Pandoc HTML.")
