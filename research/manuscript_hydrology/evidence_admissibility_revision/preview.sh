#!/usr/bin/env bash
set -euo pipefail
source=${1:?Provide reconstructed manuscript Markdown}
assets=${2:?Provide the integrated-arrival edition directory containing figures}
out=${3:?Provide an output HTML path}
log=$(mktemp)
trap 'rm -f "$log"' EXIT
pandoc --from markdown --to html5 --standalone --embed-resources --mathml --section-divs \
  --resource-path="$assets" --metadata pagetitle="Disaster Relief Thesis: Evidence Admissibility Source Preview" \
  "$source" -o "$out" 2>"$log"
test ! -s "$log" || { cat "$log" >&2; exit 1; }
python3 - "$out" <<'PY'
from html.parser import HTMLParser
from pathlib import Path
import sys

class Check(HTMLParser):
    counts = {tag:0 for tag in ('img','svg','table','math','h2')}
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag in self.counts: self.counts[tag] += 1
        if tag == 'img': assert d.get('src','').startswith('data:image/png;')
        if tag in ('script','iframe','link','object','embed'): assert not any(k in d for k in ('src','href','data'))
        if tag == 'image': assert (d.get('href') or d.get('xlink:href') or 'data:').startswith(('#','data:'))

chk=Check()
chk.feed(Path(sys.argv[1]).read_text())
assert all(chk.counts[k]==v for k,v in {'img':2,'svg':9,'table':39,'math':41}.items())
print('11 embedded visual assets; 39 tables; 41 MathML nodes')
PY
