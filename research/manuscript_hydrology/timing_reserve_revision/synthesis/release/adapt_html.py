"""Bind the reviewed U reader to the conclusion synthesis and add Appendix V navigation."""
from pathlib import Path
from hashlib import sha256
import sys
p=Path(sys.argv[1]).read_bytes()
assert sha256(p).hexdigest()=="070504e8cc5a1d4ff3dcb77ec53256498267b79ee9f400bb4caeed1a2c2ea811"
s=p.decode()
edits={
 "37caa72ec6405fc2f71fd7093f91f3b64efd65f67f2d92f11d73976dbaa87588":"7aed49514aa756796d72f84e7bd0cde198fea744cfa9f60dcd1775783f31045a",
 "Joint route risk and validation boundaries revision, 5 December 2026":"Warning timing, immediate relief safeguards and conclusions, 6 December 2026",
 "pagetitle=Joint route risk and validation boundaries":"pagetitle=Warning timing, immediate relief safeguards and conclusions",
 r'"\n\n## List of figures\n",':r'"\n\n- [Appendix V Timing and causal stock safeguards](#appendix-v-timing-and-causal-stock-safeguards)"'+"\n            "+r'"\n\n## List of figures\n",',
 r'"\n\n## Chapter 1 Introduction\n",':r'"\n- **V1.** Follow-up checks and the claims they support"'+"\n            "+r'"\n\n## Chapter 1 Introduction\n",',
}
for x,y in edits.items():
    assert s.count(x)==1,x
    s=s.replace(x,y,1)
Path(sys.argv[2]).write_text(s)
