"""Build the optional complete six-chapter source without altering the fixed review copy."""
import argparse
import hashlib
import json
import re
from pathlib import Path

BASE = "a5ac3b2e4b94faf981d4769811834692fd507c7d2c858ddaf8af50b984c15872"
ADD = "191fc4924ac51b8e7aea9740ca0c81fc5880d84764c55735ce1f81b303c410d7"
SRC = "e3e0700c9ef6106afc29ce0dc3ff344c61de67d6"
EVIDENCE = "3fa278db947db4f2df1ae414e6b5a0483b7f0ce1"
LINK_PREFIX = "../../../funding_rl/"


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def build(base, annex):
    require(sha(base)==BASE and sha(annex)==ADD, "Unreviewed source or funding insert")
    t=base.decode()
    a=annex.decode()
    a=a.split("\n## Chapter 3: methods to insert after the chronological funding protocol\n\n",1)[1]
    methods,body=a.split("\n## Chapter 4: results paragraph and compact integration table\n\n")
    res,interpret=body.split("\n## Chapters 5 and 6: interpretation and conclusion\n\n")
    disc,remaining=interpret.split("\n\n",1)
    conclusion,trace=remaining.split("\n\n**Claim trace:** ",1)
    trace=trace.split(". No additional empirical claims",1)[0]
    trace=re.sub(r"\]\(([A-Z_]+\.md)\)",lambda m:"]("+LINK_PREFIX+m[1]+")",trace)
    links=set(re.findall(r"\]\("+re.escape(LINK_PREFIX)+r"([A-Z_]+\.md)\)",trace))
    require(len(links)==7,"Unexpected evidence links")

    patch = [
        ("Supervisor-review draft, 28 November 2026", "Optional research source edition, 30 November 2026 (not the fixed supervisor copy)"),
        ("## List of figures", "- [Appendix I Funding research evidence map](#appendix-i-funding-research-evidence-map)\n\n## List of figures"),
        ("## Chapter 1 Introduction", "- **T19.** Funding architecture, screening and one-step correction sensitivity\n\n## Chapter 1 Introduction"),
        ("## Chapter 4 Results", "### 3.6 Historical funding architecture and static correction extension\n\n"+methods.strip()+"\n\n## Chapter 4 Results"),
        ("### Physical observations and synthetic experiments", "### Historical funding architecture and static correction extension\n\n**Table T19.** Matched historical funding studies on 376 held declarations with earlier-year, episode-purged training, with no learned component using the held target. The known-band row is evaluator-only.\n\n"+res.strip()+"\n\nSee [Appendix I](#appendix-i-funding-research-evidence-map) for the locked protocols and exact reproduction artifacts.\n\n### Physical observations and synthetic experiments"),
        ("## Chapter 6 Conclusion", "### Amount estimation and review are distinct\n\n"+disc.strip()+"\n\n## Chapter 6 Conclusion"),
        ("## References", conclusion.strip()+"\n\n## References"),
    ]
    out=t
    for key,new in patch:
        require(out.count(key)==1,"Non-unique chapter anchor: "+key)
        out=out.replace(key,new,1)
    appendix="\n\n## Appendix I Funding research evidence map\n\n**Claim trace:** "+trace+".\n\nUse the result-specific numerical environment, the immutable pre-FY2025 inputs and the explicitly earlier/episode-purged memberships. The funding reports record both working and failed parity gates. Prefer the complete historical prediction ledgers and standalone checks to the summary table when reproducing any value. No sequential financial controller or independent prospective validation is claimed.\n"
    out+=appendix
    oldrefs=lambda s:set(re.findall(r"\]\((?!https?://|#)([^)]+)\)",s))
    require(oldrefs(out)-oldrefs(t)=={LINK_PREFIX+x for x in links}, "Dependency scope changed")
    require(re.findall(r"^## Chapter (\d)",out,re.M)==list("123456"),"Chapter boundary")
    require(re.findall(r"^## Appendix ([A-Z])",out,re.M)==list("ABCDEFGHI"),"Appendix boundary")
    require(out.count("**Table T19.**")==1 and out.count("**T19.**")==1, "Table listing")
    restored=out[:-len(appendix)]
    for key,new in reversed(patch):
        require(restored.count(new)==1,"Reversal ambiguity")
        restored=restored.replace(new,key,1)
    require(restored.encode()==base,"Unrelated manuscript content changed")
    meta={"output_sha256":sha(out.encode()),"base_sha256":BASE,"base_commit":SRC,
          "funding_insert_sha256":ADD,"funding_evidence_commit":EVIDENCE,"chapters":6,
          "appendices":9,"new_tables":["T19"],"new_relative_evidence":sorted(links),
          "status":"Optional complete Markdown source. No new formatted release or institutional clearance."}
    return out,meta


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for n in ("prior","insert","out"):
        p.add_argument(n,type=Path)
    x=p.parse_args()
    t,m=build(x.prior.read_bytes(),x.insert.read_bytes())
    x.out.mkdir()
    (x.out/"THESIS_RESEARCH_FUNDING_EDITION.md").write_text(t)
    (x.out/"funding_manuscript_manifest.json").write_text(json.dumps(m,indent=2,sort_keys=True)+"\n")


if __name__=="__main__":
    main()
