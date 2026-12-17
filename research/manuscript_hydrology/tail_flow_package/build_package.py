"""Rebuild the standalone review candidate without changing the delivered release."""
from pathlib import Path
from hashlib import sha256
import fitz, json, sys, zipfile, shutil, tempfile, re
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
baseline,native,notebook,source,output=map(lambda p:Path(p).resolve(),sys.argv[1:])
def digest(p):
    return sha256(p.read_bytes()).hexdigest()
def verify(p,h):
    assert digest(p)==h,p
verify(baseline,"9cac5a0f63bda2434e1d72ac0c0ebcc0f8cf7260fe9ac1996e7e50cb1a15079d")
verify(native/"Tail_Flow_Review.pdf","1e376d9754bbbebb6c9f30ef331d573c9bca139f9f1454621fd8ef1c7ffefe0b")
verify(source,"d6fa5e7fd3cd231455efdd0ae1fa3d3ef1c5843b20995bdb2d759237449b057d")
verify(native/"Tail_Flow_Review.docx","4daf4c30771e42356799f516b2b70bc80c945c284609ba7067b113820aa46500")
class Links(HTMLParser):
    def __init__(self):super().__init__();self.href=[]
    def handle_starttag(self,t,aa):
        a=dict(aa)
        if t=="a" and "href" in a:self.href.append(a["href"])
with tempfile.TemporaryDirectory(prefix="thesis-release-") as work:
    stage=Path(work)
    with zipfile.ZipFile(baseline) as z:
        assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))
        assert all(not Path(s).is_absolute() and ".." not in Path(s).parts for s in z.namelist())
        z.extractall(stage)
    m=stage/"manuscript"
    loc=json.loads((m/"LOCATORS.json").read_text())["locators"]
    (m/"Post_W_Review.docx").unlink();(m/"Post_W_Review.pdf").unlink()
    for n in ("Tail_Flow_Review.docx","Tail_Flow_Review.pdf"):
        shutil.copyfile(native/n,m/n)
    shutil.copyfile(source,m/"Manuscript_Source.md")
    shutil.rmtree(stage/"notebook")
    shutil.copytree(notebook,stage/"notebook")
    assert all(not x.is_symlink() for x in stage.rglob("*"))
    for refline in (stage/"notebook/SHA256SUMS").read_text().splitlines():
        h,rel=refline.split("  ",1);verify(stage/"notebook"/rel,h)
    d=fitz.open(m/"Tail_Flow_Review.pdf");assert len(d)==100
    norm=lambda s:" ".join(s.split())
    page=[norm(p.get_text()) for p in d]
    for _,j in json.loads((native/"pdf.json").read_text())["destinations"].items():
        loc[j["section"]+" "+next(s[0].split(maxsplit=2)[1] for s in json.loads((native/"native.json").read_text())["sections"] if s[0].split()[0]==j["section"])]=j["body_page"]
    # Skip preliminary Contents and lists and find a unique body-page occurrence.
    loc={" ".join(k.split()):v for k,v in loc.items()}
    for k in loc:
        candidates=[i for i,t in enumerate(page[3:],4) if norm(k) in t]
        assert len(candidates)==1,(k,candidates)
        loc[k]=candidates[0]
    w=loc["Appendix W Evidence admission"]
    assert w==99
    (m/"LOCATORS.json").write_text(json.dumps({"pdf_sha256":digest(m/"Tail_Flow_Review.pdf"),"locators":loc},indent=2,sort_keys=True)+"\n")
    rows=["# 100-page supervisor-review edition: page map","","This map applies only to Tail_Flow_Review.pdf. Appendix W remains outside the inherited Word contents; the landing page links directly to it.","","| Section | PDF page |","|---|---:|"]
    for k,i in sorted(loc.items(),key=lambda p:p[1]):
        rows.append(f"| {k} | [p. {i}](Tail_Flow_Review.pdf#page={i}) |")
    (m/"REVIEW_MAP.md").write_text("\n".join(rows)+"\n")
    start=stage/"START_HERE.html"
    s=start.read_text().replace("Integrated Evidence Review Revision","Rare-Band and Streamflow Review Edition")
    s=s.replace("98-page","100-page").replace("Post_W_Review.","Tail_Flow_Review.").replace("#page=97",f"#page={w}").replace("pages 97–98","pages 99–100")
    s=s.replace("Open the executed evidence notebook","Open the 13-cell executed evidence notebook")
    s=s.replace("Appendix W, T43 and the earlier editions remain unchanged as separate archives.","Prior review editions remain unchanged as separate archives.")
    start.write_text(s)
    parser=Links();parser.feed(s)
    for h in parser.href:
        u=urlsplit(h); assert not u.scheme and (stage/unquote(u.path)).is_file(),h
    sums=stage/"SHA256SUMS";sums.unlink()
    files=sorted(x for x in stage.rglob("*") if x.is_file())
    sums.write_text("".join(f"{digest(p)}  {p.relative_to(stage).as_posix()}\n" for p in files))
    with zipfile.ZipFile(output,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for p in sorted([*files,sums]):
            name=p.relative_to(stage).as_posix()
            i=zipfile.ZipInfo(name,date_time=(2026,12,17,0,0,0));i.external_attr=0o100644<<16
            z.writestr(i,p.read_bytes(),compress_type=zipfile.ZIP_DEFLATED,compresslevel=9)
    print(json.dumps(dict(members=len(files)+1,hashes=len(files),locators=len(loc),links=len(parser.href),appendix_w_page=w,bytes=output.stat().st_size,sha256=digest(output)),indent=2))
