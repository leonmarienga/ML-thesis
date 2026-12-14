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
assert cursor == len(left["blocks"]) == 721
assert Counter(new)=={"Header":1,"Para":6,"Table":1}
for pattern in (r"<img\b[^>]+>",r"<svg\b.*?</svg>",r"<math\b.*?</math>"):
    pat=re.compile(pattern,re.S)
    assert pat.findall(base_html)==pat.findall(revised_html)
assert len(re.findall(r"<img\b",revised_html))+len(re.findall(r"<svg\b",revised_html))==11
assert len(re.findall(r'id="chapter-[1-6]-[^"]+"',revised_html))==6
flat=re.sub(r"\s+"," ",revised_html)
for phrase in ("81.91%", "39.93%", "245", "59.57%", "22.22%", "Six were flagged", "80 of 135", "rare-event problem"):
    assert phrase in flat,phrase
for suffix in ("openfema_forest_replay/REPORT.md", "track_a_claim_validity/REPORT.md", "target_blind_clean_rebuild/REPORT.md"):
    assert suffix in revised_html,suffix
print("721 ordered predecessor blocks retained; one heading, one table and six paragraphs added.")
print("Six chapters, 11 figures, identical MathML and three verified evidence links.")
