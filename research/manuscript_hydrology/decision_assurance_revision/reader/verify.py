"""Compare HTML using an independent document parser."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import sys
from lxml import html, etree

def check(old, new, receipt):
    ob, nb = old.read_bytes(), new.read_bytes()
    assert sha256(ob).hexdigest() == 'b0303fa4253c9eb35512f08f3c0a666d1b3f23d4b71c8fcb48b3f6df1cd08fb6'
    a,b = html.fromstring(ob), html.fromstring(nb)
    serial = lambda xs: [etree.tostring(x,with_tail=False) for x in xs]
    for tag in ("img","math"):
        assert serial(a.xpath(f"//{tag}")) == serial(b.xpath(f"//{tag}"))
    tt = b.xpath("//table[@id='t25-comparison']")[0]
    assert tt.get('aria-labelledby') == 't25-caption' and tt.get('tabindex') == '0'
    old_tables=a.xpath("//table")
    assert serial(old_tables)==serial(b.xpath("//table[not(@id='t25-comparison')]"))
    assert len(tt.xpath("./tbody/tr"))==8
    for witness in ("15.340", "8.276", "6.264", "0/30", "0/9", "179", "+3.4", "−4.0", "85%"):
        assert witness in tt.text_content()
    expected=["https://github.com/leonmarienga/ML-thesis/blob/"+h+"/"+p
              for h,p,_ in (x.split("\t") for x in receipt.read_text().splitlines()[1:])]
    assert tt.xpath(".//a/@href")==expected and len(expected)==9
    ids=b.xpath("//@id")
    assert len(set(ids))==len(ids)
    internal=b.xpath("//a[starts-with(@href,'#')]/@href")
    assert a.xpath("//a[starts-with(@href,'#')]/@href")==internal
    assert all(x[1:] in ids for x in internal)
    for attr in ("src","srcset","poster","data"):
        vals=b.xpath(f"//@{attr}")
        assert all(x.startswith(("data:image/png;","data:image/svg+xml;")) for x in vals)
    assert not b.xpath("//script|//iframe|//object|//embed|//link|//form")
    for css in b.xpath("//style/text()"):
        assert "url(" not in css.lower() and "@import" not in css.lower()
    oldlinks=Counter(a.xpath("//a/@href"))
    assert Counter(b.xpath("//a/@href"))-oldlinks==Counter(expected)
    assert not oldlinks-Counter(b.xpath("//a/@href"))
    return dict(old_embedded_images=len(a.xpath("//img")),mathml=len(b.xpath("//math")),
                old_table_count=len(old_tables),new_rows=8,links_added=len(expected),
                internal_links=len(internal),internal_targets=len(set(internal)),
                html_sha256=sha256(nb).hexdigest())

if __name__=="__main__":
    print(json.dumps(check(*map(Path,sys.argv[1:])),sort_keys=True,indent=2))
