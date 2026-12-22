#!/usr/bin/env python3
"""Navigation structure audit only; no browser, link opening or rerendering."""
import hashlib
import io
import json
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import fitz
import pypdf

archive = Path(sys.argv[1])
digest = lambda data: hashlib.sha256(data).hexdigest()
stamp = '76acd2c509dd42b11d1e9090a21aad1c8cba5f6123769b369caa180a32d8c4b6'
before = digest(archive.read_bytes())
assert before == stamp, 'not the sealed review edition'
with ZipFile(archive) as z:
    pdf = z.read('manuscript/Comparison_Review_Layout.pdf')
    docx = z.read('manuscript/Comparison_Review_Layout.docx')

raw = pypdf.PdfReader(io.BytesIO(pdf))
render = fitz.open(stream=pdf, filetype='pdf')
assert len(raw.pages) == len(render) == 108
pages = {p.indirect_reference.idnum: i for i, p in enumerate(raw.pages)}
pdf_uri = Counter()
pdf_internal = Counter()
for i, page in enumerate(raw.pages):
    for ref in page.get('/Annots', []):
        a = ref.get_object()
        assert a.get('/Subtype') == '/Link'
        if '/Dest' in a:
            p = a['/Dest'][0]
            pdf_internal[(i, pages[p.idnum])] += 1
        else:
            assert a['/A']['/S'] == '/URI'
            uri = a['/A']['/URI']
            assert urlsplit(uri).scheme == 'https' and urlsplit(uri).netloc
            pdf_uri[(i, str(uri))] += 1

ind_uri = Counter()
ind_internal = Counter()
for i, page in enumerate(render):
    words = [fitz.Rect(row[:4]) for row in page.get_text('words')]
    for item in page.get_links():
        rect = item['from']
        assert page.rect.contains(rect) and rect.width > 0 and rect.height > 0
        assert any(rect.contains((w.tl+w.br)*.5) for w in words), (i+1,item)
        if item['kind'] == fitz.LINK_URI:
            ind_uri[(i,item['uri'])] += 1
        else:
            assert item['kind'] == fitz.LINK_GOTO and 0 <= item['page'] < len(render)
            ind_internal[(i,item['page'])] += 1
assert pdf_uri == ind_uri and pdf_internal == ind_internal
assert sum(pdf_uri.values()) == 463 and sum(pdf_internal.values()) == 67
toc = [(title, page) for lvl, title, page in render.get_toc() if lvl == 1 and title.startswith('Chapter ')]
assert len(toc) == 6
clean = lambda s:' '.join(s.split())
for i, (title, page) in enumerate(toc,1):
    assert title.startswith(f'Chapter {i} ')
    assert clean(title) in clean(render[page-1].get_text())

with ZipFile(io.BytesIO(docx)) as z:
    doc = ET.fromstring(z.read('word/document.xml'))
    rel = ET.fromstring(z.read('word/_rels/document.xml.rels'))
w = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
r = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
bookmarks = Counter(e.get(w+'name') for e in doc.iter(w+'bookmarkStart'))
external_rels = {a.get('Id'):a.get('Target') for a in rel if a.get('Type','').endswith('/hyperlink') and a.get('TargetMode')=='External'}
word_uris = set()
anchors = 0
for link in doc.iter(w+'hyperlink'):
    if link.get(r+'id'):
        word_uris.add(external_rels[link.get(r+'id')])
    elif link.get(w+'anchor'):
        assert bookmarks[link.get(w+'anchor')] == 1
        anchors += 1
    else:
        raise AssertionError('hyperlink without a target')
assert word_uris == {url for _,url in pdf_uri} and len(word_uris) == 325
assert anchors == 67
assert digest(archive.read_bytes()) == before
result = dict(zip_sha256=before,pdf_sha256=digest(pdf),docx_sha256=digest(docx),
             pdf_pages=len(render), pdf_internal_annotations=sum(pdf_internal.values()),
             pdf_https_annotations=sum(pdf_uri.values()), unique_https_targets=len(word_uris),
             docx_internal_hyperlinks=anchors, docx_bookmarks=len(bookmarks),
             chapter_pages=[p for _,p in toc], pypdf=pypdf.__version__, pymupdf=fitz.VersionBind)
print(json.dumps(result, indent=2))
