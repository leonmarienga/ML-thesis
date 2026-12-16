"""Test offline links in a freshly extracted review ZIP."""
from html.parser import HTMLParser
from pathlib import Path
import os
import sys
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]).resolve()
class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag=='a':
            self.links.append(d['href'])
links=Links()
links.feed((root/'START_HERE.html').read_text())
assert len(links.links)==13
anchors=[]
for href in links.links:
    u=urlsplit(href)
    p=(root/u.path).resolve()
    assert not u.scheme and not u.netloc and p.is_relative_to(root) and p.is_file(),href
    if u.fragment: anchors.append((p.name,u.fragment))
assert anchors==[('Thesis_Appendix_W.pdf','page=96')]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ['THESIS_CHROMIUM'],args=['--no-sandbox'])
    for width in (390,1180):
        ctx=browser.new_context(offline=True,viewport={'width':width,'height':900})
        page=ctx.new_page()
        errors=[]
        requests=[]
        page.on('request',lambda r: requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
        page.on('pageerror',lambda e: errors.append(str(e)))
        path=root/'START_HERE.html'
        page.goto(path.as_uri())
        assert '97-page' in page.locator('header').inner_text()
        assert page.evaluate('document.documentElement.scrollWidth') <= width
        for href in (x for x in links.links if x.endswith('.html')):
            page.locator(f'a[href="{href}"]').click()
            assert page.url == (root/href).resolve().as_uri()
            assert page.locator('body').inner_text().strip()
            assert page.evaluate('document.documentElement.scrollWidth') <= width
            page.go_back()
            assert page.url==path.as_uri()
        assert not errors and not requests, (errors,requests)
        ctx.close()
    browser.close()
print('13 local targets, 1 PDF-page pointer, 6 real viewer navigations; no overflow, remote request or page error.')
