"""Confirm candidate PDF links, page bounds and source landmarks."""
import fitz,json,hashlib,sys
from pathlib import Path
d=fitz.open(sys.argv[1]); spec=json.load(open(sys.argv[2]))
dest={}
for title,key,_,_ in spec["sections"]:
    section=title.split()[0]
    toc=[]
    for page in d[:4]:
        for r in page.search_for(section+" "+title.split()[1]):
            matches=[l for l in page.get_links() if l["kind"]==fitz.LINK_GOTO and (l["from"] & r).get_area()>0.5*r.get_area()]
            if matches:
                assert len(matches)==1
                toc.append((page.number,matches[0]))
    assert len(toc)==1,(title,toc)
    origin,link=toc[0]
    target=d[link["page"]]
    body=target.search_for(section+" "+title.split()[1])
    assert any(abs(r.y0-link["to"].y)<30 for r in body),(title,body,link)
    dest[key]={"section":section,"contents_page":origin+1,"body_page":target.number+1}
seen={l.get("uri") for page in d for l in page.get_links()}
assert set(spec["external_urls"])<=seen
for p in d:
    assert round(p.rect.width)==595 and round(p.rect.height)==842
    for x0,y0,x1,y1,s,*_ in p.get_text("blocks"):
        if s.strip(): assert x0>=-1 and y0>=-1 and x1<=p.rect.width+1 and y1<=p.rect.height+1,(p.number+1,s)
print(json.dumps({"pages":len(d),"page_size":"A4","destinations":dest,"external_urls_verified":len(spec["external_urls"]),"pdf_sha256":hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()},indent=2))
