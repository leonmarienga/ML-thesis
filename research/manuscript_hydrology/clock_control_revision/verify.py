"""Independent structural check: only four new paragraphs under existing headings."""
from collections import Counter
from html.parser import HTMLParser
import hashlib, json, re, subprocess, sys
from pathlib import Path

parent, updated = map(Path, sys.argv[1:])


def pandoc(source, target):
    return subprocess.check_output(["pandoc", "-f", "markdown", "-t", target, str(source)])


def dump(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True)


a, b = (json.loads(pandoc(source, "json")) for source in (parent, updated))
starts = ("The Nashville follow-up fixed", "The selected March 2021 Nashville case",
          "The Stawamus audit corroborated", "The Nashville comparison shows")
sections = ("3.20", "4.20", "4.20", "5.13")
new, found, kept = [], [], []
last = None


def strings(x):
    if isinstance(x, dict):
        if x.get("t") == "Str":
            yield x["c"]
        else:
            yield from strings(x.get("c"))
    elif isinstance(x, list):
        for v in x:
            yield from strings(v)


for block in b["blocks"]:
    plain = " ".join(strings(block))
    if block["t"] == "Header":
        last = plain.split()[0]
    if block["t"] == "Para" and plain.startswith(starts):
        new.append(block)
        found.append(last)
    else:
        kept.append(block)
assert tuple(found) == sections, found
assert kept == a["blocks"] and b["meta"] == a["meta"]
metrics = Counter(block["t"] for block in kept)
assert metrics["Table"] == 33
assert sum(block["t"] == "Header" and " ".join(strings(block)).startswith("Chapter ")
           for block in kept) == 6
comparison = updated.read_bytes()
for section in Path(__file__).with_name("INSERTIONS.md").read_bytes().split(b"@@ ")[1:]:
    insert = section.strip().split(b"\n\n", 1)[1] + b"\n\n"
    assert comparison.count(insert) == 1
    comparison = comparison.replace(insert, b"", 1)
assert comparison == parent.read_bytes()
links = re.findall(r"https://github\.com/leonmarienga/ML-thesis/blob/[0-9a-f]{40}/[^\s\x22]+/REPORT\.md", dump(new))
assert len(set(links)) == len(links) == 4
assert "830 of 912" in parent.read_text() and "91.01%" in parent.read_text()
assert "143 reserved FY2025" in parent.read_text()


class Tags(HTMLParser):
    def __init__(self, data):
        super().__init__()
        self.count = Counter()
        self.feed(data.decode())

    def handle_starttag(self, tag, attrs):
        self.count[tag] += 1


c, d = (Tags(pandoc(source, "html5")).count for source in (parent, updated))
assert c["img"] == d["img"] == 11 and c["table"] == d["table"] == 33
assert d["p"] - c["p"] == 4 and d["a"] - c["a"] == 4
print(dump({"new_paragraphs": len(new), "unchanged_parent_blocks": len(kept),
            "exact_parent_after_removal": True, "verified_section_order": list(sections),
            "tables": d["table"], "figures": d["img"], "pinned_report_links": len(links),
            "sha256": hashlib.sha256(updated.read_bytes()).hexdigest()}))
