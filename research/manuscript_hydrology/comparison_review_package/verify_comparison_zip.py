"""Read the successor from a fresh extraction and replay both notebook suites."""
import hashlib,json,os,posixpath,sys,tempfile,re,subprocess
from html.parser import HTMLParser
from pathlib import Path,PurePosixPath
from urllib.parse import urlsplit
from zipfile import ZipFile
archive=Path(sys.argv[1]).resolve()
with ZipFile(archive) as z, tempfile.TemporaryDirectory() as td:
    paths=z.namelist()
    assert len(paths)==len(set(paths)) and not z.testzip()
    for n in paths:
        p=PurePosixPath(n)
        assert not p.is_absolute() and ".." not in p.parts and "\\" not in n
    root=Path(td)
    z.extractall(root)
    allowed={n:d for d,n in [l.split("  ",1) for l in (root/"SHA256SUMS").read_text().splitlines()]}
    assert set(paths)==set(allowed)|{"SHA256SUMS"}
    for n,d in allowed.items():
        assert hashlib.sha256((root/n).read_bytes()).hexdigest()==d,n
    class Links(HTMLParser):
        def __init__(self):
            super().__init__();self.links=[]
        def handle_starttag(self,tag,attrs):
            if tag=="a": self.links.extend(v for k,v in attrs if k=="href")
    landing=Links()
    landing.feed((root/"START_HERE.html").read_text())
    assert len(landing.links)==17
    for link in landing.links:
        l=urlsplit(link)
        assert not (l.scheme or l.netloc)
        assert l.path in paths,link
    m=json.loads((root/"manuscript/LOCATORS.json").read_bytes())
    doc="manuscript/Comparison_Review_Layout.pdf"
    assert m["pdf_sha256"]==allowed[doc] and m["pages"]==108
    links=re.findall(r'\[p\. (\d+)\]\(([^)#]+)#page=(\d+)\)',(root/"manuscript/REVIEW_MAP.md").read_text())
    assert len(links)==len(m["locators"])==71
    assert all(p==fragment and path==Path(doc).name for p,path,fragment in links)
    assert sorted(int(x[0]) for x in links)==sorted(m["locators"].values())
    r=subprocess.run([sys.executable,"-I","-B","replay.py","--check","--legacy","../notebook"],
        cwd=root/"comparison_notebook",capture_output=True,check=True,timeout=150)
    assert not r.stderr
    print(json.dumps({"members":len(paths),"hashes":len(allowed),"landing_links":len(landing.links),
        "locators":len(links),"replay":r.stdout.decode().splitlines(),
        "zip_sha256":hashlib.sha256(archive.read_bytes()).hexdigest(),
        "current_browser_test":False,"scope":"selected archive replays, not full training"},indent=2))
