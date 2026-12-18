"""Build the separate, deterministic 104-page review package."""
from hashlib import sha1, sha256
from html.parser import HTMLParser
import json, re, shutil, sys, tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

baseline,native,source,notebook,district,output=map(Path,sys.argv[1:])
def sha(p):return sha256(p.read_bytes()).hexdigest()
def guard(p,h):assert sha(p)==h,p
guard(baseline,"3756fb51cfca9d0775036a466c22c03dce8c36663c73eaea94aa89a500fc27ab")
guard(source,"cf0b35f78cefb5cb23f240e105f8975afb598344a90b4c5b5d791d0aad29ddb3")
doc="Paired_Support_Repaired"
pdf=native/(doc+".pdf")
guard(pdf,"034eaecbae9c1736b428ac4c30af92e4dd2ceb8945007bae8a7c58ac9ecd7471")
guard(native/(doc+".docx"),"d0219f204920911f0a660c87df2dde3581913531227b451f543c9160d120a788")
guard(notebook/"Evidence_Companion.executed.ipynb","f3a31c87bf20e0dbb3fc5aa4c369e2241c0adfc5f45adeb5901c68819557f81a")
class Links(HTMLParser):
    def __init__(self):super().__init__();self.links=[]
    def handle_starttag(self,tag,attrs):
        if tag=="a": self.links.append(dict(attrs)["href"])

with tempfile.TemporaryDirectory(prefix="paired-thesis-") as tmp:
    stage=Path(tmp)
    with ZipFile(baseline) as z:
        members=z.namelist()
        assert z.testzip() is None and len(members)==len(set(members))
        assert all(not Path(p).is_absolute() and ".." not in Path(p).parts for p in members)
        z.extractall(stage)
    m=stage/"manuscript"
    for ext in (".docx",".pdf"):
        (m/("Tail_Flow_Review"+ext)).unlink()
        shutil.copyfile(native/(doc+ext),m/(doc+ext))
    shutil.copyfile(source,m/"Manuscript_Source.md")
    for x in ("LOCATORS.json","REVIEW_MAP.md"):shutil.copyfile(native/"refreshed_map"/x,m/x)
    loc=json.loads((m/"LOCATORS.json").read_text())
    assert loc["pdf_sha256"]==sha(pdf) and loc["pages"]==104 and len(loc["locators"])==58
    old_notebook=stage/"notebook"
    shutil.rmtree(old_notebook)
    shutil.copytree(notebook,old_notebook)
    for line in (old_notebook/"SHA256SUMS").read_text().splitlines():
        h,p=line.split("  ",1)
        guard(old_notebook/p,h)
    sub=stage/"prototype"/"district"
    sub.mkdir()
    for name,git in {"index.html":"3b10737112a1106523a310fae2388a8c681a9c39","inspector.js":"2c73d8b3258fa9aac887f14d43c0ff732a4e5b95"}.items():
        x=(district/name).read_bytes()
        assert sha1(f"blob {len(x)}\0".encode()+x).hexdigest()==git
        (sub/name).write_bytes(x)
    start=stage/"START_HERE.html"
    html=start.read_text().replace("Rare-Band and Streamflow Review Edition","Paired Evidence and Logistics Review Edition")
    for a,b in [("100-page","104-page"), ("Tail_Flow_Review",doc), ("#page=99","#page=103"), ("99–100","103–104"), ("13-cell","17-cell")]:
        assert a in html
        html=html.replace(a,b)
    html=html.replace('</ul><p>Notices', '<li><a href="prototype/district/index.html">Inspect fictional district receipts and community coverage</a></li>\n</ul><p>Notices')
    html=html.replace("The notebook replays", "This ZIP is standalone. No other ZIP or overlay is needed. The notebook replays")
    start.write_text(html)
    parser=Links()
    parser.feed(html)
    for h in parser.links:
        u=urlsplit(h)
        assert not u.scheme and not u.netloc and (stage/unquote(u.path)).is_file(),h
    assert f"manuscript/{doc}.pdf#page=103" in parser.links
    assert len(parser.links)==14
    for name,n in loc["locators"].items():
        assert f"{doc}.pdf#page={n}" in (m/"REVIEW_MAP.md").read_text()
    (stage/"SHA256SUMS").unlink()
    assert not any(p.is_symlink() or p.name=="__pycache__" for p in stage.rglob("*"))
    files=sorted(p for p in stage.rglob("*") if p.is_file())
    (stage/"SHA256SUMS").write_text("".join(f"{sha(p)}  {p.relative_to(stage).as_posix()}\n" for p in files))
    with ZipFile(output,"w",compression=ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted(files+[stage/"SHA256SUMS"]):
            i=ZipInfo(p.relative_to(stage).as_posix(),date_time=(2026,12,18,0,0,0))
            i.external_attr=0o100644<<16
            z.writestr(i,p.read_bytes(),compress_type=ZIP_DEFLATED,compresslevel=9)
    print(json.dumps(dict(members=len(files)+1,pages=104,locators=len(loc["locators"]),local_links=len(parser.links),demos=4,bytes=output.stat().st_size,sha256=sha(output)),indent=2))
