"""Verify ordered carry-forward, new evidence, and rendered structure."""
from collections import Counter
import json
from pathlib import Path
import re
import sys

base, revised, base_html, revised_html = [Path(arg).read_text() for arg in sys.argv[1:]]
left, right = map(json.loads, (base, revised))
assert left["meta"] == right["meta"]
cursor = 0
new = []
for block in right["blocks"]:
    if cursor < len(left["blocks"]) and left["blocks"][cursor] == block:
        cursor += 1
    else:
        new.append(block["t"])
assert cursor == len(left["blocks"]) == 705
assert Counter(new) == {"Header": 3, "Para": 6}
for pattern in (r"<img\b[^>]+>", r"<svg\b.*?</svg>", r"<math\b.*?</math>"):
    pattern = re.compile(pattern, re.S)
    assert pattern.findall(base_html) == pattern.findall(revised_html)
assert len(re.findall(r"<img\b", revised_html))+len(re.findall(r"<svg\b", revised_html)) == 11
assert len(re.findall(r'id="chapter-[1-6]-[^"]+"', revised_html)) == 6
flat = re.sub(r"\s+", " ", revised_html)
phrases = ("52.39 and 72.44 L/s", "52.97 and 101.92", "0.0236 L/s",
           "43,691.43", "3.147 m outside", "No field event",
           "is not measured soil moisture")
assert all(phrase in flat for phrase in phrases), [x for x in phrases if x not in flat]
for item in ("35eec412c262a301daad7cb5778efda82f1c1ba1/research/synthetic/swmm_antecedent_state",
             "17a3cb7c26e232d256364f28cf96f2c68a7f120d/research/physical/walnut_gulch_lh104_gate"):
    assert f'href="https://github.com/leonmarienga/ML-thesis/blob/{item}/REPORT.md"' in revised_html
print("705 ordered predecessor blocks preserved; three headings and six paragraphs added.")
print("Six chapters, 11 figures, unchanged MathML and two pinned evidence links.")
