"""Check source carry-forward, rendered structure and exact cited evidence links."""
from collections import Counter
import json
from pathlib import Path
import re
import sys

base, revised, base_html, revised_html = [Path(arg).read_text() for arg in sys.argv[1:]]
left, right = map(json.loads, (base, revised))
assert left["meta"] == right["meta"]
cursor, new = 0, []
for block in right["blocks"]:
    if cursor < len(left["blocks"]) and left["blocks"][cursor] == block:
        cursor += 1
    else:
        new.append(block["t"])
assert cursor == len(left["blocks"]) == 714
assert Counter(new)=={"Header":1,"Para":6}
for pattern in (r"<img\b[^>]+>",r"<svg\b.*?</svg>",r"<math\b.*?</math>"):
    pat=re.compile(pattern,re.S)
    assert pat.findall(base_html)==pat.findall(revised_html)
assert len(re.findall(r"<img\b",revised_html))+len(re.findall(r"<svg\b",revised_html))==11
assert len(re.findall(r'id="chapter-[1-6]-[^"]+"',revised_html))==6
flat=re.sub(r"\s+"," ",revised_html)
for phrase in ("56.31 L/s","0:18 UTC","1.037 m","ten six-minute values were inferred","68 area rows for 13 declarations","All outcomes remain unopened","4.50 for the unaided script","5.25 for the automated comparator","20 pinned inputs"):
    assert phrase in flat,phrase
for url in ["https://github.com/leonmarienga/ML-thesis/blob/1eba9502c0e0b74899f5071db06d76256e9d6e0a/research/physical/charleston_interval_gate/REPORT.md","https://github.com/leonmarienga/ML-thesis/blob/0523dbf287224c9bd574912ce7ce3810e74d17f8/research/funding_rl/forward_fy27_oct_nov/REPORT.md","https://github.com/leonmarienga/ML-thesis/blob/11c7fdd81e8047b3a9b8b0afe91e38c48d82fc3f/research/synthetic/swmm_report_support/REPORT.md","https://github.com/leonmarienga/ML-thesis/blob/025c8a4493fd5d646c2df75259221e73e4ac1107/research/followup_20261128/rq5_sealed_score_reconciliation/REPORT.md","https://github.com/leonmarienga/ML-thesis/blob/faf14447ca11daf68bad80b3f8810c61cf425bbf/research/manuscript_hydrology/evidence_companion_after_t40/REPORT.md"]:
    assert f'href="{url}"' in revised_html,url
print("714 predecessor blocks retained; one heading and six paragraphs added.")
print("Six chapters, 11 figures, identical MathML and five exact evidence links verified.")
