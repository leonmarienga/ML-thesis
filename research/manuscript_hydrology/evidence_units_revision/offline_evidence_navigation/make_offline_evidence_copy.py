"""Create a link-corrected companion to the exact sealed T29 HTML, without editing it."""
import collections
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import re,sys
from urllib.parse import unquote,urlsplit
from zipfile import ZipFile

ARCHIVE='a0ff25dd5274fc7368150306f2eb3b9b0da6579db8bb9df22b858bb46ea72bf2'
READER='6ad42a0a3bb681d1ce127670fe0d9fef7d41869c47d1541bf8111ddbd6d77f99'
ANCHOR=re.compile(r'<a\b[^>]*\bhref="([^"]+)"[^>]*>')
EDITION='evidence/research/followup_20261128/manuscript_integrated_arrival/edition/'
def hashfile(p):return sha256(p.read_bytes()).hexdigest()
class Read(HTMLParser):
    def __init__(self):
        super().__init__();self.href=[];self.ids=set();self.events=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        if tag=='a' and 'href' in a:
            self.href.append(a['href'])
            attrs=[(k,v) for k,v in attrs if k!='href']
        self.events.append(('tag',tag,attrs))
    def handle_endtag(self,tag):self.events.append(('end',tag))
    def handle_data(self,s):self.events.append(('text',s))
def parse(s):
    p=Read();p.feed(s);p.close();return p
def need(b,m):
    if not b:raise ValueError(m)
def main():
    z,root=map(Path,sys.argv[1:3]); root=root.resolve()
    need(hashfile(z)==ARCHIVE,'Wrong sealed archive')
    with ZipFile(z) as sealed:
        need(sealed.read("SHA256SUMS")== (root/"SHA256SUMS").read_bytes(),"Extracted manifest differs from sealed archive")
    manifest={name:d for line in (root/'SHA256SUMS').read_text().splitlines() for d,name in [line.split('  ',1)]}
    old=root/'evidence-units/reading-copy.html'
    out=old.with_name('reading-copy-with-local-evidence.html')
    base=old.read_text()
    need(hashfile(old)==READER,'Wrong manuscript HTML')
    read=parse(base); links=collections.Counter(read.href); fixes={}
    for link in links:
        u=urlsplit(link)
        if u.scheme or not u.path:continue
        need(not u.fragment and not u.query and not u.netloc,'Unclassified local link')
        if u.path.startswith('../../../funding_rl/'):
            p='evidence/research/'+u.path.removeprefix('../../../')
        else:
            p=EDITION+u.path
        path=(root/p).resolve()
        need(path.is_relative_to(root) and path.is_file() and manifest.get(p)==hashfile(path),'Unverified local file: '+p)
        need(not (old.parent/u.path).is_file(),'Original link unexpectedly works: '+link)
        fixes[link]='../'+p
    need(len(fixes)==22 and sum(links[u] for u in fixes)==23,'Unclassified link count')
    updated=ANCHOR.sub(lambda m:m[0].replace('href="'+m[1]+'"','href="'+fixes[m[1]]+'"',1)
                       if m[1] in fixes else m[0],base)
    check=parse(updated)
    need(read.events==check.events,'Changed content outside href attributes')
    need(check.href==[fixes.get(u,u) for u in read.href],'Unapproved link change')
    need(all(unquote(x[1:]) in check.ids for x in check.href if x.startswith('#')),'Broken internal heading')
    need(len(check.href)==253,'Unexpected anchor count')
    with out.open('x') as f:f.write(updated)
    print(f'Found {len(fixes)} unique local targets, fixed {sum(links[u] for u in fixes)} hrefs, preserved {len(read.href)} total anchors.')
    print(f'Companion SHA-256 {hashfile(out)}')
    for a,b in sorted(fixes.items()):print(f'{a}\t{b}')
if __name__=='__main__':main()
