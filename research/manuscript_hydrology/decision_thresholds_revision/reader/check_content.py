"""Independent DOM audit of inherited material, new cells and offline dependencies."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys
from lxml import etree, html


def read(path):
    return html.fromstring(Path(path).read_bytes())


def canon(nodes):
    return [etree.tostring(n, encoding="unicode", with_tail=False) for n in nodes]


def main(previous, current):
    a, b = map(read, (previous, current))
    for q, n in [("//table", 34), ("//math", 132), ("//img", 11), ("//a[starts-with(@href,'#')]", 32)]:
        old = a.xpath(q)
        new = b.xpath(q + ("[not(@id='t24-comparison')]" if q == "//table" else ""))
        assert len(old) == n and canon(old) == canon(new), q
    all_ids = Counter(b.xpath("//*/@id"))
    assert max(all_ids.values()) == 1
    targets = b.xpath("//a[starts-with(@href,'#')]/@href")
    assert len(set(targets)) == 30 and all(h[1:] in all_ids for h in targets)
    assert all(x.startswith(("data:image/",)) for x in b.xpath("//img/@src"))
    assert not b.xpath("//script|//iframe|//object|//embed|//link|//source|//video|//audio")
    assert not b.xpath("//*[not(self::img)]/@src")
    assert not b.xpath("//style[contains(.,'url(') or contains(.,'@import')]")
    table, = b.xpath("//table[@id='t24-comparison'][@aria-labelledby='t24-caption'][@tabindex='0']")
    assert "Exact fictional" in table.getprevious().text_content()
    rows = [[c.text_content().strip() for c in r.xpath("td")] for r in table.xpath("tbody/tr")]
    assert rows == [
        ["Accurate, 10%", "98.00%", "80.00%", "90.00%", "90.00%"],
        ["Accurate, 50%", "90.00%", "80.00%", "90.00%", "90.00%"],
        ["Noisy, 10%", "96.13%", "61.81%", "90.00%", "72.09%"],
        ["Same noisy proxy, 50%", "80.87%", "61.81%", "82.04%", "72.09%"],
        ["Degraded proxy, 50%", "80.87%", "61.81%", "70.15%", "48.32%"],
    ]
    normalized = [" ".join(i.text_content().split()) for i in b.xpath("//li")]
    t23 = next(i for i, t in enumerate(normalized) if t.startswith("T23."))
    assert normalized[t23+1].startswith("T24.") and normalized[t23+2].startswith("Q1.")
    for part in ("3.22 Observation identity", "4.22 Source identity", "5.15 Evidence requirements"):
        assert sum(" ".join(n.text_content().split()).startswith(part) for n in b.xpath("//h3")) == 1, part
    outgoing = lambda x: Counter(x.xpath("//a[not(starts-with(@href,'#'))]/@href"))
    old, new = outgoing(a), outgoing(b)
    assert not old-new
    added = list((new-old).elements())
    assert len(added) == 8 and sum(u.startswith("https://github.com/leonmarienga/ML-thesis/blob/") for u in added) == 6
    assert sorted(u for u in added if "github.com" not in u) == [
        "https://proceedings.neurips.cc/paper/2019/hash/8fb21ee7a2207526da55a679f0332de2-Abstract.html",
        "https://www.oig.dhs.gov/sites/default/files/assets/Mgmt/OIG_06-32_Mar06.pdf",
    ]
    assert "supervisor-review candidate; not formal submission" in " ".join(b.text_content().split())
    print(json.dumps({"clean_html_sha256": sha256(Path(current).read_bytes()).hexdigest(),
          "unchanged_tables": 34, "unchanged_math": 132, "unchanged_images": 11,
          "tables": 35, "t24_comparison_cells": 20, "internal_links": 32, "unique_targets": 30,
          "added_outgoing_links": 8, "autoload_remote_dependencies": 0}, sort_keys=True))


if __name__ == "__main__":
    main(*sys.argv[1:])
