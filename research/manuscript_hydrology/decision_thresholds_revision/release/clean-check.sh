#!/usr/bin/env bash
set -euo pipefail
clean=$(realpath "$1")
receipt=$(realpath "$2")
code=$(cd "$(dirname "$0")" && pwd)
scratch=$(mktemp -d "$receipt"/reader-clean.XXXXXX)
cd "$clean"
python -B -I -S reader-build/adapt_html.py reader-build/build_parent.py "$scratch/synthesis.py"
python -B -I -S reader-build/adapt_clock_html.py "$scratch/synthesis.py" "$scratch/clock.py"
python -B -I -S reader-build/adapt_sampling_html.py "$scratch/clock.py" "$scratch/sampling.py"
python -B -I -S reader-build/adapt_reader.py "$scratch/sampling.py" "$scratch/fixture.py"
python -B -I -S reader-build/thresholds/adapt_reader.py "$scratch/fixture.py" "$scratch/thresholds.py"
python -B -I -S "$scratch/fixture.py" thresholds-revision/parent.md evidence reader-build/resources.json "$scratch/fixture.html" > "$scratch/FIXTURE.json"
test "$(sha256sum "$scratch/fixture.html" | cut -d' ' -f1)" = daba2ba23a4cca477a2278b6fdda343a630618c38ac1de0d276a0d802eeeb55a
python -B -I -S "$scratch/thresholds.py" Manuscript_Source.md evidence reader-build/resources.json "$scratch/thresholds.html" > "$receipt/READER_CLEAN.json"
cmp reading-copy.html "$scratch/thresholds.html"
cmp "$receipt/READER_CLEAN.json" reader-build/thresholds/BUILD.json
python -B reader-build/thresholds/check_content.py "$scratch/fixture.html" "$scratch/thresholds.html" > "$receipt/CONTENT_CLEAN.json"
cmp "$receipt/CONTENT_CLEAN.json" reader-build/thresholds/CONTENT.json
node reader-build/thresholds/check_reader.cjs "$PWD/reading-copy.html" > "$receipt/BROWSER_CLEAN.json"
cmp "$receipt/BROWSER_CLEAN.json" reader-build/thresholds/BROWSER.json
node "$code/smoke-demos.cjs" "$PWD" > "$receipt/DEMOS_CLEAN.json"
node demo-checks/check-reserve.cjs "$PWD/viewer-joint-reserve.html" "$PWD/appendix-s/notebook/stage/research/synthetic/joint_reserve" > "$receipt/RESERVE_CLEAN.json"
node demo-checks/check-thresholds.cjs "$PWD/viewer-service-thresholds.html" "$PWD/appendix-t/notebook/stage/research/synthetic/service_threshold_routing/results.csv" > "$receipt/SERVICE_CLEAN.json"
stem=Thesis_Evidence_Thresholds_Revision
pdfinfo "$stem.pdf" | grep -E '^Pages:|^Page size:|^Encrypted:' > "$receipt/FORMAT_CLEAN.txt"
grep -E '^Pages: +69$' "$receipt/FORMAT_CLEAN.txt"
grep -E 'Page size:.*A4' "$receipt/FORMAT_CLEAN.txt"
python -B -I -S - "$stem.docx" >> "$receipt/FORMAT_CLEAN.txt" <<'PY'
from zipfile import ZipFile
from xml.etree import ElementTree as X
from sys import argv
with ZipFile(argv[1]) as z:
    assert z.testzip() is None
    d=X.fromstring(z.read("word/document.xml"))
    media=[n for n in z.namelist() if n.startswith("word/media/") and not n.endswith("/")]
    ns={"m":"http://schemas.openxmlformats.org/officeDocument/2006/math","w":"http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    math,tables=len(d.findall(".//m:oMath",ns)),len(d.findall(".//w:tbl",ns))
    assert (math,tables,len(media))==(132,35,11)
    print(f"Verified source-native equations: {math}; editable tables: {tables}; images: {len(media)}")
PY
