from pathlib import Path
from hashlib import sha256
import sys

src,dst=map(Path,sys.argv[1:])
raw=src.read_bytes()
assert sha256(raw).hexdigest()=='003532b0fcd231109e48f03ebe02d1055a5592769da7f7754f1a6b92856cf9dd'
text=raw.decode()
toc=[
('Chapter 3 Methodology','3.35 Align the evidence with the intended decision','align-the-evidence-with-the-intended-decision'),
('Chapter 4 Results','4.36 New evidence boundaries and structural sensitivity','new-evidence-boundaries-and-structural-sensitivity'),
('Chapter 5 Discussion and limitations','5.26 What the additional evidence justifies','what-the-additional-evidence-justifies'),
('Chapter 6 Conclusion','6.6 Scope after the additional source and prototype checks','scope-after-the-additional-source-and-prototype-checks')]
lines=text.splitlines(keepends=True)
for chapter,title,anchor in toc:
    hits=[i for i,line in enumerate(lines) if line.startswith(f'- [{chapter}](#')]
    assert len(hits)==1 and text.count('### '+title+'\n')==1
    lines.insert(hits[0]+1,f'  - [{title}](#{anchor})\n')
i=lines.index('## Chapter 1 Introduction\n')
lines[i:i]=['- **T42.** Exact historical band matches for the workbook forest\n',
            '- **T43.** Selected source-admission and model stress-test results\n','\n']
dst.write_bytes(''.join(lines).encode())
