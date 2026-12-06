"""Scope the prior Word renderer to the checked next source revision."""
import hashlib
from pathlib import Path
import sys

p=Path(sys.argv[1]).read_bytes()
if hashlib.sha256(p).hexdigest()!="e17ccc51f127028acc8915e5e1e2126e9e216bb851e3cc438a7b028b8bbb71f9":
    raise ValueError("unexpected parent formatter")
s=p.decode()
updates={
    "37caa72ec6405fc2f71fd7093f91f3b64efd65f67f2d92f11d73976dbaa87588":"c7ee2b6e1850695e6ad789ffbbdd198476f7e006a1990c2e4c5f9c71224a6280",
    "Joint route risk and validation boundaries revision, 5 December 2026":"Warning timing and immediate relief safeguards revision, 6 December 2026",
    "Joint route risk and validation boundaries revision for supervisor review":"Warning timing and immediate relief safeguards revision for supervisor review",
    r'"\n\n## List of figures\n",':r'"\n\n- [Appendix V Timing and causal stock safeguards](#appendix-v-timing-and-causal-stock-safeguards)"'+"\n            "+r'"\n\n## List of figures\n",',
    r'"\n\n## Chapter 1 Introduction\n",':r'"\n- **V1.** Follow-up checks and the claims they support"'+"\n            "+r'"\n\n## Chapter 1 Introduction\n",',
    "[OPQRSTU]":"[OPQRSTUV]",
    '("Question",(1.03,1.65,2.22,1.47),3)':'("Question",(1.03,1.65,2.22,1.47),4)',
    'len(doc.tables)==32':'len(doc.tables)==33',
    '"tables":32':'"tables":33',
}
for old,new in updates.items():
    if s.count(old)!=1:
        raise ValueError("nonunique adaptation anchor: "+old)
    s=s.replace(old,new,1)
Path(sys.argv[2]).write_text(s)
