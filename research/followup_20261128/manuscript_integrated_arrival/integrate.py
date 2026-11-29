"""Assemble Appendix G into the pinned optional six-chapter source."""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path

PRIOR = "34d3340996542888f2119a8435850468c2390ad73b83131cd8924168150bc672"
ANNEX = "8e0594159f85ef124b59294f72362a647bf41f755e6bcba777961bfa2a56d636"
EDITS = [
    ("- [Appendix F Incomplete requests and simulated minimum service](#appendix-f-incomplete-requests-and-simulated-minimum-service)",
     "\n- [Appendix G Conditional service loss after dispatch](#appendix-g-conditional-service-loss-after-dispatch)", False),
    ("- **T16.** Service-floor bounds under valid and misspecified ceilings",
     "\n- **T17.** Mean least-served-zone coverage under modeled post-dispatch loss", False),
    ("### 3.5 Allocation, legacy reinforcement learning and research interface",
     "\n\nAppendix G adds a separate post-dispatch sensitivity. Unlike the request-underreporting experiment in Appendix F, it holds the demand denominator and chosen shipments fixed and varies only modeled arrival yield. Neither experiment measures real disruptions.", True),
    ("### Simulated allocation",
     "\n\nIn Appendix G, the mean least-zone coverage of the max-min policy fell from 40.30% to 30.80% at a modeled 25% relative loss of arrival yield in the three highest-vulnerability zones. Average policy rankings were unchanged. The within-world reversals are exploratory and use the same synthetic worlds.", True),
    ("## Chapter 5 Discussion and limitations",
     "\n\nAppendix G does not show that closure regimes are more resilient. In those worlds, some zones already receive little or no modeled service, leaving less service that can be lost.", True),
    ("## Chapter 6 Conclusion",
     "\n\nThe allocation evaluation must distinguish planned shipments from modeled service within the decision horizon. The fixed-dispatch sensitivity did not test adaptive logistics or validate availability, usable receipt, or service with actual records.", True),
]

def verified(path, expected):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f"Input hash mismatch: {path.name}")
    return raw.decode("utf-8")

def one(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Expected one anchor: {old[:80]}")
    return text.replace(old, new, 1)

def integrate(base, annex):
    result = base
    pairs = []
    for head, addition, prose in EDITS:
        # Put the signposts after the complete heading, never into an anchor label.
        old = head+"\n" if prose else head
        new = head+addition+"\n" if prose else head+addition
        result = one(result, old, new)
        pairs.append((old, new))
    suffix = "\n\n"+annex
    result += suffix
    reversed_text = result.removesuffix(suffix)
    for old, new in reversed(pairs):
        reversed_text = one(reversed_text, new, old)
    if reversed_text != base:
        raise ValueError("The earlier source could not be exactly recovered")
    return result

def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("base", type=Path)
    p.add_argument("annex", type=Path)
    p.add_argument("output", type=Path)
    opts = p.parse_args()
    result = integrate(verified(opts.base, PRIOR), verified(opts.annex, ANNEX)).encode("utf-8")
    opts.output.mkdir()
    (opts.output/"THESIS_ALLOCATION_ARRIVAL_FOLLOWUP.md").write_bytes(result)
    manifest = {
        "prior_sha256": PRIOR, "appendix_g_sha256": ANNEX,
        "manuscript_sha256": sha256(result).hexdigest(),
        "exact_prior_recovered": True, "insertions": len(EDITS),
        "scope": "Optional Markdown edition, not the fixed supervisor release",
    }
    (opts.output/"manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True)+"\n", encoding="utf-8")

if __name__ == "__main__":
    main()
