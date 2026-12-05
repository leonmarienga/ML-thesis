"""Adapt the previous exact illustrated reading-copy formatter."""
from pathlib import Path
from hashlib import sha256
import sys

p=Path(sys.argv[1]).read_bytes()
assert sha256(p).hexdigest()=="b661a12006784ff3c49be074f6b956c2baa50dbd8fcaa550610cf85e55dc8d67"
s=p.decode()
edits={
 "a182045c731b4d06260db93c7c2b07cc72747cda1c60a074cecf692831a208e7":"37caa72ec6405fc2f71fd7093f91f3b64efd65f67f2d92f11d73976dbaa87588",
 "Geographic support and service thresholds revision, 5 December 2026":"Joint route risk and validation boundaries revision, 5 December 2026",
 "pagetitle=Geographic support and service thresholds sensitivity":"pagetitle=Joint route risk and validation boundaries",
 r'"\n\n## List of figures\n",':r'"\n\n- [Appendix U Joint route disruption and validation boundaries](#appendix-u-joint-route-disruption-and-validation-boundaries)"'+"\n            "+r'"\n\n## List of figures\n",',
 r'"\n\n## Chapter 1 Introduction\n",':r'"\n- **U1.** Joint route disruption and validation evidence"'+"\n            "+r'"\n\n## Chapter 1 Introduction\n",',
 '    pre, post = report.split("\\n## Appendix L ", 1)':(
    "    before, marker, after = report.partition(\"### 3.19 \")\n"
    "    part, end, remain = after.partition(\"## Chapter 4 Results\")\n"
    "    require(bool(marker and end), \"Missing section 3.19 presentation anchors\")\n"
    '    part = re.sub(r"\\$([a-z]+)\\$", lambda m: r"\\(" + m[1] + r"\\)", part)\n'
    '    require("$" not in part, "Unconverted section 3.19 math")\n'
    "    report=before+marker+part+end+remain\n"
    '    pre, post = report.split("\\n## Appendix L ", 1)'),
 "equations + inline == 121":"equations + inline == 132",
}
for x,y in edits.items():
    assert s.count(x)==1,x
    s=s.replace(x,y)
Path(sys.argv[2]).write_text(s)
