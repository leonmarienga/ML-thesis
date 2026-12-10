"""Verify review locators against the exact Evidence Admissibility package (Poppler)."""
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
ARCHIVE_SHA = '0121ef26bf78d63d9ead365437fdc3e907ace5a3794a6df8c0cddfe2298a5fed'
PDF_SHA = 'f06366191d7307ca5579c17f8a8fa1fb1a20bbce370a430873f991955136aadf'
DOCX_SHA = 'd67f51d64f11616bf0f8920b4b28349baa95170ad859807b835b5cf4fdb0a442'
EDITION = 'evidence-admissibility/Thesis_Evidence_Admissibility_Revision'


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def fail_unless(predicate, label):
    if not predicate:
        raise ValueError(label)


def normalize(text):
    return re.sub(r'\s+',' ',text).strip().casefold()


def main():
    path=Path(sys.argv[1])
    fail_unless(digest(path)==ARCHIVE_SHA,'Not the sealed Evidence Admissibility edition')
    wanted=(HERE/'ARTIFACTS.txt').read_text(encoding='utf-8').splitlines()
    with ZipFile(path) as z:
        for name in wanted:
            fail_unless(z.namelist().count(name)==1 and z.getinfo(name).file_size>0,name)
        data=z.read(EDITION+'.pdf')
        fail_unless(hashlib.sha256(data).hexdigest()==PDF_SHA,'PDF hash mismatch')
        fail_unless(hashlib.sha256(z.read(EDITION+'.docx')).hexdigest()==DOCX_SHA,'Word hash mismatch')
    with tempfile.TemporaryDirectory() as scratch:
        pdf=Path(scratch)/'thesis.pdf'
        pdf.write_bytes(data)
        output=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],encoding='utf-8')
    pages=output.removesuffix('\f').split('\f')
    fail_unless(len(pages)==75,'Unexpected PDF page count')
    with (HERE/'ANCHORS.tsv').open(newline='',encoding='utf-8') as f:
        anchors=list(csv.DictReader(f,delimiter='\t'))
    fail_unless(len({a['id'] for a in anchors})==len(anchors),'Duplicate anchor id')
    for a in anchors:
        number=int(a['pdf_page'])
        fail_unless(1<=number<=len(pages) and normalize(a['expected_text']) in normalize(pages[number-1]),
                    f"{a['id']} not found on PDF page {number}")
    print(f'Verified {len(anchors)} text anchors on {len({a["pdf_page"] for a in anchors})} pages, '
          f'{len(wanted)} package paths, exact PDF and editable Word hashes.')


if __name__=='__main__':
    main()
