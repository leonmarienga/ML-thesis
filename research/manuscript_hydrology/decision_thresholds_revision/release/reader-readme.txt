From the extracted archive, using Pandoc and Python:
  scratch=$(mktemp -d)
  python -B -I -S reader-build/adapt_html.py reader-build/build_parent.py "$scratch/synthesis.py"
  python -B -I -S reader-build/adapt_clock_html.py "$scratch/synthesis.py" "$scratch/clock.py"
  python -B -I -S reader-build/adapt_sampling_html.py "$scratch/clock.py" "$scratch/sampling.py"
  python -B -I -S reader-build/adapt_reader.py "$scratch/sampling.py" "$scratch/fixture.py"
  python -B -I -S reader-build/thresholds/adapt_reader.py "$scratch/fixture.py" "$scratch/thresholds.py"
  python -B -I -S "$scratch/fixture.py" thresholds-revision/parent.md evidence reader-build/resources.json "$scratch/fixture.html"
  python -B -I -S "$scratch/thresholds.py" Manuscript_Source.md evidence reader-build/resources.json "$scratch/thresholds.html"
  cmp reading-copy.html "$scratch/thresholds.html"
  python -B reader-build/thresholds/check_content.py "$scratch/fixture.html" "$scratch/thresholds.html"

The independent DOM check needs lxml. Optional browser QA, using Playwright Core
and Chromium:
  CHROMIUM_PATH=/path/to/chromium PLAYWRIGHT_MODULE=/path/to/playwright-core \
    node reader-build/thresholds/check_reader.cjs "$PWD/reading-copy.html"

The six offline demos are kept unchanged. The reading copy and its navigation
are not a live operational decision system. See the format receipt and
thresholds-revision/format/ for the Word and PDF proof.
