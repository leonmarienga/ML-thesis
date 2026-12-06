"""Check exact new Word paragraphs and link placement in Word and the PDF."""
import re
from collections import Counter
from hashlib import sha256
import sys
import json
from pathlib import Path
from zipfile import ZipFile
import fitz
from lxml import etree

word, pdf, inserts, old = map(Path, sys.argv[1:])
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
P = "{http://schemas.openxmlformats.org/package/2006/relationships}"
rx = re.compile(r"\[([^]]+)\]\((https://github\.com/[^)]+)\)")
parts = [s.strip().split("\n\n", 1)[1] for s in inserts.read_text().split("@@ ")[1:]]
texts = [p for s in parts for p in s.split("\n\n")]
labels = ["3.20", "4.20", "4.20", "5.13"]
norm = lambda t: " ".join(t.split())
plain = lambda e: "".join(x.text or "" for x in e.iter(W+"t"))
with ZipFile(word) as z, ZipFile(old) as prior:
    root = etree.fromstring(z.read("word/document.xml"))
    rel = etree.fromstring(z.read("word/_rels/document.xml.rels"))
    ids = {x.get("Id"): x.get("Target") for x in rel.iter(P+"Relationship")}
    media = [n for n in z.namelist() if n.startswith("word/media/")]
    hashes = lambda a: Counter(sha256(a.read(n)).digest() for n in a.namelist() if n.startswith("word/media/"))
    assert len(media) == 11 and hashes(z)==hashes(prior)
expected, current, seen, count = [norm(rx.sub(r"\1", t)) for t in texts], None, {}, 0
# Pandoc applies typographic punctuation; compare common apostrophe variants.
typographic = str.maketrans({"’": "'", "‘": "'"})
for p in root.iter(W+"p"):
    actual = norm(plain(p)).translate(typographic)
    style = p.find(W+"pPr/"+W+"pStyle")
    if style is not None and style.get(W+"val") == "Heading3":
        current = actual.split()[0]
    if count < len(expected) and actual.startswith(expected[count].split(". ")[0]):
        assert actual == expected[count].translate(typographic), repr(actual)
        assert current == labels[count]
        got = [(plain(link), ids[link.get(R+"id")]) for link in p.iter(W+"hyperlink")]
        assert got == rx.findall(texts[count])
        for name, url in got:
            seen[url] = name
        count += 1
assert count == len(texts) == 4 and len(seen) == 4

d = fitz.open(pdf)
assert d.page_count > 0
dest_pages = {}
for p in d:
    for link in p.get_links():
        if (url:=link.get("uri")) in seen:
            r = link["from"]
            assert p.rect.contains(r)
            dest_pages.setdefault(url, set()).add(p.number+1)
assert dest_pages.keys() == seen.keys()
toc = {s.split()[0]: p for _,s,p in d.get_toc() if s.split()[0] in labels}
assert set(toc) == set(labels)
locations = {}
# Publishing artifacts keep the paragraph evidence in its actual section,
# not simply at least one occurrence somewhere in the file.
pages = [norm(p.get_text()) for p in d]
combined = " ".join(pages)
checks = {
    "calendar window at USGS gauge 03431500": "3.20",
    "The sampled peak was 34.60 ft": "4.20",
    "15:00–16:00 UTC window": "4.20",
    "An advisory without a sampled crossing is not a warning false alarm": "5.13",
}
for phrase, label in checks.items():
    assert combined.count(phrase)==1, phrase
    match = [i+1 for i,p in enumerate(pages) if phrase in p]
    assert len(match)==1 and toc[label] <= match[0] <= toc[label]+1, (label, match)
    locations[label] = sorted(set(locations.get(label, []) + match))
print(json.dumps({"exact_word_paragraphs":count, "byte_identical_word_images":len(media),
                  "new_active_links": {seen[u]:sorted(p) for u,p in dest_pages.items()},
                  "pdf_text_pages":locations,"section_start_pages":toc,
                  "rendered_pages":len(d)}, sort_keys=True))
