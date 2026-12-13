"""Check selected inference boundaries in the exact T33 archive across four representations."""
import hashlib
import io
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unicodedata
import xml.etree.ElementTree as ET
import zipfile

SEAL = "6cec84af3ccc33e4444db0881ffb0e1de7d6a465686134b880d9b1d84dae814f"
PREFIX = "record-range/"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


class HTMLText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out = []
        self.ignored = None

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.ignored = tag
        if tag in ("p", "td", "th", "li", "h1", "h2", "h3", "h4", "figcaption", "br"):
            self.out.append("\x1e")

    def handle_endtag(self, tag):
        if tag == self.ignored:
            self.ignored = None

    def handle_data(self, data):
        if self.ignored is None:
            self.out.append(data)


def normalize(s):
    s = unicodedata.normalize("NFKC", s).casefold()
    return re.sub(r"[^a-z0-9]", "", s)


def find_clauses(clauses, material):
    hay = normalize(material)
    pos = -1
    start = -1
    for c in clauses:
        needle = normalize(c)
        pos = hay.find(needle, pos + 1)
        if pos < 0:
            return False
        if start < 0:
            start = pos
        if pos+len(needle)-start > 800:
            return False
    return True


def check(path, checks):
    raw = path.read_bytes()
    if len(raw) != 45378877 or hashlib.sha256(raw).hexdigest() != SEAL:
        raise ValueError("input does not match the exact sealed archive")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        source = z.read(PREFIX+"Manuscript_Source.md").decode().split("\n\n")
        html = HTMLText()
        html.feed(z.read(PREFIX+"reading-copy.html").decode())
        html = "".join(html.out).split("\x1e")
        with zipfile.ZipFile(io.BytesIO(z.read(PREFIX+"Thesis_Record_Range.docx"))) as d:
            document = ET.fromstring(d.read("word/document.xml"))
            doc = ["".join(t.text or "" for t in p.iter(W+"t")) for p in document.iter(W+"p")]
        with tempfile.TemporaryDirectory() as work:
            p = Path(work)/"copy.pdf"
            p.write_bytes(z.read(PREFIX+"Thesis_Record_Range.pdf"))
            pdf = subprocess.check_output(["pdftotext", "-enc", "UTF-8", str(p), "-"], text=True).split("\f")
            assert pdf.pop() == "" and len(pdf) == 84
    combine = lambda a: [" ".join(a[i:i+2]) for i in range(len(a))]
    passages = {"source":combine(source), "html":combine(html), "word":combine(doc), "pdf":pdf}
    rows = []
    for name, clauses in checks:
        hits = {k:[i+1 for i, s in enumerate(v) if find_clauses(clauses, s)] for k,v in passages.items()}
        rows.append({"id":name,"source":bool(hits["source"]), "html":bool(hits["html"]),
                    "word":bool(hits["word"]), "pdf_pages":hits["pdf"]})
    return rows


if __name__ == "__main__":
    path = Path(sys.argv[1])
    checks = json.loads(Path(__file__).with_name("CHECKS.json").read_text())
    result = check(path, checks)
    print(json.dumps(result, indent=2))
    if not all(r["source"] and r["html"] and r["word"] and r["pdf_pages"] for r in result):
        sys.exit(1)
