"""Apply the S/T presentation changes to the sealed Appendix R Word builder."""
import hashlib
from pathlib import Path
import sys

b=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(b).hexdigest()=="0b5aaf845fcb2b09809011edb245ac9e99b867212126c915be90c85ea898801f"
s=b.decode()
edits={
 "593cfc10dbb56be7e7e419507f0e71cfbed60cfa42008627bfba32bb64b3f036":"a182045c731b4d06260db93c7c2b07cc72747cda1c60a074cecf692831a208e7",
 "Episode integrity and transfer revision, 4 December 2026":"Geographic support and service thresholds revision, 5 December 2026",
 '"\\n\\n## List of figures\\n",':
 '"\\n\\n- [Appendix S Evidence when verification is incomplete](#appendix-s-evidence-when-verification-is-incomplete)"\n'
 '            "\\n\\n- [Appendix T Geographic support and service thresholds](#appendix-t-geographic-support-and-service-thresholds)"\n'
 '            "\\n\\n## List of figures\\n",',
 '"\\n\\n## Chapter 1 Introduction\\n",':
 '"\\n- **S1.** Bounded comparisons and admissibility decisions"\n'
 '            "\\n- **T1.** Geographic support and service threshold evidence"\n'
 '            "\\n\\n## Chapter 1 Introduction\\n",',
 "[MOPQR]":"[OPQRST]",
 'for header,width in (("Question",(1.03,1.62,2.25,1.47)),("Check",(1.05,1.90,2.08,1.34))):':
 'for header,width,count in (("Question",(1.03,1.65,2.22,1.47),2),("Check",(1.05,1.90,2.08,1.34),1),("Workstream",(1.12,1.77,2.03,1.45),1)):',
 'require(len(found)==1,"Expected linked evidence table "+header)\n            table=found[0]':
 'require(len(found)==count,"Expected linked evidence table "+header)\n            for table in found:',
 'len(doc.tables)==29':'len(doc.tables)==31',
 '"tables":29':'"tables":31',
 'Episode integrity and transfer revision for supervisor review':'Geographic support and service thresholds revision for supervisor review',
}
for x,y in edits.items():
    assert s.count(x)==1,x
    s=s.replace(x,y)
start=s.index("            table.autofit=False",s.index("for header,width,count"))
stop=s.index("        for section in doc.sections",start)
s=s[:start]+"".join("    "+r if r.strip() else r for r in s[start:stop].splitlines(keepends=True))+s[stop:]
Path(sys.argv[2]).write_text(s)
