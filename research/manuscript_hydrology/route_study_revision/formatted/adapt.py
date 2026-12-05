"""Extend the pinned T Word formatter for one new appendix and chapter content."""
import hashlib
from pathlib import Path
import sys

p=Path(sys.argv[1]).read_bytes()
require_hash="7b864cc1c7685861ea5e1b655875fa5ab5fa1a6d554709695f1f405bf9ab4b06"
assert hashlib.sha256(p).hexdigest()==require_hash
s=p.decode()
edits={
    "a182045c731b4d06260db93c7c2b07cc72747cda1c60a074cecf692831a208e7":"37caa72ec6405fc2f71fd7093f91f3b64efd65f67f2d92f11d73976dbaa87588",
    "Geographic support and service thresholds revision, 5 December 2026":"Joint route risk and validation boundaries revision, 5 December 2026",
    "Geographic support and service thresholds revision for supervisor review":"Joint route risk and validation boundaries revision for supervisor review",
    r'"\n\n## List of figures\n",':r'"\n\n- [Appendix U Joint route disruption and validation boundaries](#appendix-u-joint-route-disruption-and-validation-boundaries)"'+"\n            "+r'"\n\n## List of figures\n",',
    r'"\n\n## Chapter 1 Introduction\n",':r'"\n- **U1.** Joint route disruption and validation evidence"'+"\n            "+r'"\n\n## Chapter 1 Introduction\n",',
    "[OPQRST]":"[OPQRSTU]",
    "Chapter [36]":"Chapter 3",
    '("Question",(1.03,1.65,2.22,1.47),2)':'("Question",(1.03,1.65,2.22,1.47),3)',
    "len(doc.tables)==31":"len(doc.tables)==32",
    '"tables":31':'"tables":32',
    "    # Only the new appendix uses dollar-sign math; preserve dollars in the base.":(
        "    before, marker, after = src.partition(\"### 3.19 \")\n"
        "    part, end, remain = after.partition(\"## Chapter 4 Results\")\n"
        "    require(bool(marker and end), \"Missing section 3.19 presentation anchors\")\n"
        '    part = re.sub(r"\\$([a-z]+)\\$", lambda m: r"\\(" + m[1] + r"\\)", part)\n'
        '    require("$" not in part, "Unconverted section 3.19 math")\n'
        "    src=before+marker+part+end+remain\n"
        "    # Convert dollar-sign math only in the appendices, preserving monetary values above."
    ),
}
for old,new in edits.items():
    assert s.count(old)==1,old
    s=s.replace(old,new)
Path(sys.argv[2]).write_text(s)
