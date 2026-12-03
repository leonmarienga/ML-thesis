"""Check a source rebuild without rerunning the linked experiments."""
import csv
from collections import Counter
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import sys
BASE, AFTER, SOURCE, HTML, LEDGER = map(Path, sys.argv[1:])
PIN = "81cd53f74768c77f8abc606c87d00f00efcaa3cb"
SOURCES = {
    "followup_20261128/midland_forecast_intake",
    "followup_20261128/midland_stage_gate",
    "followup_20261128/dynpound_intake",
    "synthetic/rating_clock",
    "synthetic/episode_review_budget",
    "synthetic/preposition_flex",
    "followup_20261128/rq5_attrition",
}

def nodes(item, tag):
    if isinstance(item, dict):
        if item.get("t") == tag:
            yield item["c"]
        for inner in item.values():
            yield from nodes(inner, tag)
    elif isinstance(item, list):
        for inner in item:
            yield from nodes(inner, tag)

def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True)

def compare():
    base, after = [json.loads(x.read_text()) for x in (BASE, AFTER)]
    for tag in ("Image", "Math"):
        assert list(nodes(base, tag)) == list(nodes(after, tag))
    assert len(list(nodes(after, "Image"))) == 11
    assert len(list(nodes(after, "Math"))) == 15
    old, new = [Counter(x[-1][0] for x in nodes(y, "Link")) for y in (base, after)]
    assert not old - new
    added = new - old
    expected_links = {f"https://github.com/leonmarienga/ML-thesis/blob/{PIN}/research/{s}/REPORT.md" for s in SOURCES}
    expected_links.add("#appendix-p-decision-units-and-admission")
    assert added == Counter(expected_links)
    old, new = [list(map(canonical, nodes(x, "Header"))) for x in (base, after)]
    assert [v for v in new if v in old] == old
    assert sum(h[0] == 2 and h[1][0].startswith("chapter-")
               for h in nodes(after, "Header")) == 6
    old, new = [list(nodes(x, "Table")) for x in (base, after)]
    assert len(new) == len(old)+1 == 27
    assert new[:-1] == old
    assert sha256(SOURCE.read_bytes()).hexdigest() == "f166e6d50af4ca483fa667345590541013c17e8e6d5daa074c6254ec52611ece"
    ledger = {(int(r["budget"]), Fraction(r["mixture"]), r["rule"]): Fraction(r["positive_episodes"])
              for r in csv.DictReader(LEDGER.open())}
    cells = [x.strip().split(" | ") for x in SOURCE.read_text().splitlines() if x.startswith(("| 2 |", "| 3 |", "| 4 |")) and ("Independent |" in x or "Nested positives |" in x)]
    assert len(cells) == 6
    for line, (budget, r) in zip(cells, ((k,r) for k in (2,3,4) for r in (0,1))):
        assert line[0] == "| " + str(budget)
        assert line[1] == ("Nested positives" if r else "Independent")
        measured = tuple(Fraction(Decimal(x.rstrip(" |"))) for x in line[2:])
        assert measured == tuple(ledger[budget,r,rule] for rule in ("row_rank","spread","known_law"))

class Navigation(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.hrefs = []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"])
        if tag == "a" and a.get("href","").startswith("#"):
            self.hrefs.append(a["href"][1:])

compare()
nav = Navigation()
nav.feed(HTML.read_text())
assert len(nav.ids) == len(set(nav.ids))
assert set(nav.hrefs) <= set(nav.ids)
assert "appendix-p-decision-units-and-admission" in nav.hrefs
print(json.dumps({"chapters":6, "figures_preserved":11, "math_nodes_preserved":15,
                  "tables_total":27, "additional_source_links":7,
                  "internal_link_instances_resolved":len(nav.hrefs),
                  "p1_numeric_cells_checked":18, "prior_link_instances_preserved":True,
                  "image_embedding_checked":False}, sort_keys=True))
