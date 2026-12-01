"""Integrate Appendix L alongside the input edition; no third-party dependencies."""
from hashlib import sha256
from pathlib import Path
import re
import sys

base, output = map(Path, sys.argv[1:])
annex = Path(__file__).with_name("ANNEX_L.md")
path = base.resolve().parent
if output.resolve().parent != path or output.resolve() == base.resolve():
    raise ValueError("Use a distinct filename next to the pinned source to retain relative links")

def pinned(p, expected):
    b = p.read_bytes()
    if sha256(b).hexdigest() != expected:
        raise ValueError(f"Unexpected bytes: {p.name}")
    return b.decode("utf-8")

source = pinned(base, "a06c1911ee586abbede96d258e1123c6f12ca370d8e6d513446dc62924db1ea3")
l = pinned(annex, "0c70773a25aa0c7909e2598bf83f1d583cfc42eee2696e0c8e3de0600a00571f")
l = re.sub(r"^(#{1,2}) ", r"\1# ", l, flags=re.M)
l, replacements = re.subn(r"^## Appendix L\.", "## Appendix L", l, flags=re.M)
assert replacements == 1
l, replacements = re.subn(r"^\*\*Status:\*\* Manuscript source supplement[^\n]+", 
    "This appendix extends RQ2, RQ4 and the methods for RQ5. It does not revise the frozen RQ1 benchmark, use reserved FY2025 funding outcomes or estimate a participant effect.", l, flags=re.M)
assert replacements == 1

def insert_before(marker, paragraphs):
    global source
    marker = "\n" + marker + "\n"
    if source.count(marker) != 1:
        raise ValueError(f"Expected one marker: {marker!r}")
    source = source.replace(marker, "\n" + paragraphs.rstrip() + "\n\n" + marker[1:])

insert_before("## List of figures", "- [Appendix L Decision-time evidence and allocation under uncertain arrivals](#appendix-l-decision-time-evidence-and-allocation-under-uncertain-arrivals)")
insert_before("## Chapter 1 Introduction", "- **L1.** Simulated allocation at declared and adverse arrival distributions")
insert_before("## Chapter 4 Results", """### 3.10 Decision-time eligibility and uncertain single-dispatch arrivals

For an authenticity claim, eligibility at a decision cutoff requires separate evidence of edition receipt and compatibility of spatial support, units and datum. An issue label is used only for label-time sensitivity. In the synthetic allocation extension, uncertainty affects the received quantities rather than the shipment-side stock and capacity constraints. A shared exact scorer applies to all submitted plans. The primary outcome is the least-served positive-demand zone; the secondary outcome is weighted total delivery. Appendix L defines the scorer, prespecified comparison and unavailable world-known diagnostic. This one-dispatch setting is distinct from the legacy sequential budget experiment.""")
insert_before("## Chapter 5 Discussion and limitations", """### 4.10 Provenance checks and the cost of optimizing one allocation objective

The Florence edition check, the Saint Helena stage records and the Garissa geometry audit exposed different gaps: an edition appeared eligible by physical time before its issue label, same-gauge archived and approved values differed, and original vector files did not support a direct exposure estimate. None establishes verified first receipt or a new score for forward prediction. Appendix L gives the evidence chain.

On 24 fictional packets, direct expected-minimum optimization improved expected least-zone service relative to mean-arrival substitution in six packets and tied it in 18, but average worst-world coverage fell from 11.07% to 9.38%. The ambiguity-aware rule also lost in all 24 packets when the true delay probability was outside its declared uncertainty interval. Table L1 shows how the objective changes the interpretation of the same modeled decision.""")
insert_before("## Chapter 6 Conclusion", """### 5.3 Eligibility and objective choice

A record's timestamp, issuer and apparent geographic overlap are not interchangeable with documented availability and compatible measurement support. These distinctions explain why the newest physical evidence strengthens the screening protocol but does not independently validate funding prediction. Similarly, the modeled gain in expected service does not establish better adverse-world coverage. The decision support interface should make the chosen objective and its uncertainty assumptions inspectable. The shared scorer has been verified on fictional plans; no equivalent three-arm participant workflow was evaluated.""")
insert_before("## References", """The additional checks reinforce two practical limits: authenticate the specific edition and spatial or measurement support before claiming decision-time evidence, and separate expected service from protection against adverse scenarios. The shared scorer makes those comparisons reproducible on fictional inputs, without establishing improved outcomes for relief recipients or a benefit from human–AI advice.""")
insert_before("## Appendix B Allocation frontier", """Appendix L adds separately archived audit and synthetic scoring artifacts. Its results are not regenerated by the existing executed archive notebook. The evidence and verification routines are linked at the corresponding claims; they are not a representation of clean retraining or independent field validation.""")
insert_before("## Appendix D Implemented formulations", """The common scorer in Appendix L is a standalone candidate for the planned comparison. Use equivalent case constraints and initial information, compare against an unassisted second look, and retain realized arrivals on the evaluation side only. No participant evidence has been collected for this comparison.""")
label = "Consolidated research edition, 30 November 2026 (for academic review, not formal submission)"
assert source.count(label) == 1
source = source.replace(label, "Decision evidence revision, 1 December 2026 (manuscript source; not formal submission)")
output.write_bytes((source.rstrip() + "\n\n" + l.strip() + "\n").encode())
