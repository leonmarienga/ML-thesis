"""Re-anchor Pandoc's body-level bookmarks inside their actual heading paragraphs."""
from collections import Counter
from pathlib import Path
import argparse
from zipfile import ZipFile
from lxml import etree as E

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
XML = "word/document.xml"

def require(ok, detail):
    if not ok:
        raise ValueError(detail)

def repair(src, dst):
    with ZipFile(src) as before, ZipFile(dst, "x") as after:
        root = E.fromstring(before.read(XML))
        body = root.find(W+"body")
        targets = Counter(e.get(W+"anchor") for e in root.iter(W+"hyperlink") if e.get(W+"anchor"))
        starts = {}
        ends = {}
        for e in root.iter(W+"bookmarkStart"):
            n = e.get(W+"name")
            require(n not in starts, f"Duplicate bookmark: {n}")
            starts[n] = e
        for e in root.iter(W+"bookmarkEnd"):
            n = e.get(W+"id")
            require(n not in ends, f"Duplicate bookmark end: {n}")
            ends[n] = e
        for anchor in targets:
            start = starts[anchor]
            end = ends[start.get(W+"id")]
            require(start.getparent() is body and end.getparent() is body, f"Unexpected scope: {anchor}")
            heading = start.getnext()
            require(heading is not None and heading.tag == W+"p", f"No immediate paragraph: {anchor}")
            style = heading.find(f"{W}pPr/{W}pStyle")
            require(style is not None and style.get(W+"val") == "Heading2", f"Not an expected heading: {anchor}")
            body.remove(start)
            body.remove(end)
            heading.insert(1, start)  # Preserve pPr as first child.
            heading.append(end)
        updated = E.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
        for info in before.infolist():
            after.writestr(info, updated if info.filename == XML else before.read(info))
    print(f"Re-anchored {len(targets)} headings used by {sum(targets.values())} links.")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("original", type=Path)
    p.add_argument("candidate", type=Path)
    a = p.parse_args()
    repair(a.original, a.candidate)
