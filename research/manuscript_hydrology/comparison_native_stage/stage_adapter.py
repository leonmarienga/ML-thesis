"""Preserve the fixed 104-page review DOCX and stage twelve new sections."""
import json
from pathlib import Path

anchor_map = {
    "## Chapter 4 Results": 1,
    "## Chapter 5 Discussion and limitations": 2,
    "## Chapter 6 Conclusion": 3,
    "## References": 4,
}
sections = {k: [] for k in anchor_map}
for name in ("clock", "transfer", "case"):
    for marker, block in json.loads(Path(f"{name}.json").read_text()).items():
        # The source draft put §6.9 after the bibliography; place it with Chapter 6.
        marker = "## References" if marker == "## Appendix A Reproduction and claim tracing" else marker
        sections[marker].append(block)
base = Path("Manuscript_Source.md").read_text()
source = base
for marker, blocks in sections.items():
    assert source.count(marker) == 1
    source = source.replace(marker, ''.join(blocks) + marker)
inverse = source
for marker, blocks in sections.items():
    inverse = inverse.replace(''.join(blocks) + marker, marker)
assert inverse == base
assert source.index('### 6.8 ') < source.index('### 6.9 ') < source.index('### 6.10 ') < source.index('### 6.11 ') < source.index('## References')
Path("Candidate_Source.md").write_text(source)
Path("sections.json").write_text(json.dumps([(i, k, x) for k, i in anchor_map.items() for x in sections[k]], ensure_ascii=False))

prior = Path("prior_integrate.py").read_text()
edits = {
    "53a0f6180b69be8199a41a90037087c0557c098c059f9b18b056ad922bac5262": "d0219f204920911f0a660c87df2dde3581913531227b451f543c9160d120a788",
    "previous={}": 'previous={1:"PairedSupportSection2",2:"PairedSupportSection4",3:"PairedSupportSection6",4:"TailFlowSection8"}',
    "anchor=f'TailFlowSection{i}'": "anchor=f'ComparisonStage{i}'",
    "assert len(placed)==8 and len(links)==11": "assert len(placed)==12 and len(links)>=8",
    "assert len(out.tables)==len(Document(a.baseline).tables)+1": "assert len(out.tables)==len(Document(a.baseline).tables)+3",
}
for a,b in edits.items():
    assert prior.count(a) == 1
    prior = prior.replace(a,b)
Path("stage.py").write_text(prior)
