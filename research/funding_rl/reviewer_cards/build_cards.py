"""Verify immutable archived funding summaries and emit supervisor-review anchors.

Input directory contains exactly the named pre-FY2025 files fetched from BASE's
research/funding_rl/. No workbook, labels, classifier fitting or network needed.
"""
from pathlib import Path
import argparse
import gzip
import hashlib
import io
import json
import tarfile

BASE = "e1c4bced51d8d0c8f03a9a7b64859e72f88986de"
PINS = {
    "baseline_metrics.json": "56739d0ce8f1098bac70235054acd6aea1dab7bd",
    "static_results.json.gz": "28a601b661cd1968d70d676c13cb33ef88c23f38",
    "band_results.json.gz": "0918b00d42753055230f4a85c43abf63c895db3c",
    "screen_results.json": "612d8a9d29150ec89bd6f677e5e726dc3a98a46d",
    "reward_actions.json.gz": "54beb325d63ff06ed53a7a486bd9da608d3a2a2b",
    "physical_controller.json.gz": "57a23ba6d58c10a040b2e7308e611bd88114ee33",
    "BAND_COUNT_RESULTS.md": "833733c955480103bb71b2d4458cdde263cd9c3d",
    "nested_router_pinned.tar.gz": "80b9cf98a0fa5977d1fdb9bc1eb28a7084897049",
    "THESIS_FUNDING_RL_ADDENDUM.md": "544bcd580efae397c1ab2f55890a547306a08bee",
}

def require(flag, reason):
    if not flag:
        raise ValueError(reason)

def read(p, name):
    b = (p / name).read_bytes()
    digest = hashlib.sha1(f"blob {len(b)}\0".encode() + b).hexdigest()
    require(digest == PINS[name], f"Unexpected Git blob for {name}")
    return b

def million(n):
    return f"{n / 1e6:.3f}"

def stack(b):
    return "/".join(str(b[k]) for k in ["python", "numpy", "pandas", "scipy", "sklearn"])

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("pinned_dir", type=Path)
    p.add_argument("output", type=Path)
    o = p.parse_args()
    items = {name:read(o.pinned_dir, name) for name in PINS}
    def load(name):
        b = items[name]
        return json.loads(gzip.decompress(b) if name.endswith(".gz") else b)

    a = load("baseline_metrics.json")
    s = load("static_results.json.gz")
    b = load("band_results.json.gz")
    w = load("screen_results.json")
    r = load("reward_actions.json.gz")
    p = load("physical_controller.json.gz")
    with tarfile.open(fileobj=io.BytesIO(items["nested_router_pinned.tar.gz"]),mode="r:gz") as tf:
        n = json.load(tf.extractfile("nested_gate_pinned/receipt.json"))
    require((a["held"],a["episodes"],a["tail"]) == (376,325,13), "Unexpected baseline denominator")
    require((w["unique_episode_groups"],w["positive_cases"],r["cases"],r["tail_cases"]) == (325,13,376,13), "Unexpected matched denominators")
    require(a["matches_archived_within_one_cent"], "Archive amount check did not pass")
    require(b"11 of 13" in items["THESIS_FUNDING_RL_ADDENDUM.md"], "Addendum screening claim changed")
    limit = n["absolute_probability_tolerance"]
    folds = n["outer"]
    require(len(folds) == 6 and not n["all_outer_passed"] and n["inner_pairs_completed"] == 0, "Transfer performed")
    require([k for k,x in folds.items() if not x["passed"]] == ["2022"], "Wrong losing fold")
    require(folds["2022"]["max_probability_delta"] > limit and sum(x["route_mismatch_n"] for x in folds.values()) == 0, "Parity reasoning changed")
    c = p["primary"]["values_minus_flags_uncorrected"]
    require(c["interval"][0] < 0 < c["interval"][1] and p["coverage"]["declaration_rows_any"] == 49, "Physical-evidence scope")
    require(len(r["primary"]) == 6 and all(x["sampled_minus_full"] > 0 for x in r["primary"].values()), "Reward-action contrast")
    clear = sum(x["bound"][0] > 0 for x in r["primary"].values())
    require(clear == 5, "Reward-action interval count")
    primary = w["results"]["10"]
    for arm in primary.values():
        require((arm["n"],arm["alerts"],arm["tp"],arm["fp"],arm["fn"]) == (376,40,11,29,2), "Matched screens mismatch")
    b6 = b["metrics"]["fixed6"]
    require((b6["tail_amount_hits"],b6["tail_amount_false_positive"]) == (10,35), "Unmatched point differs")
    require(set(b["folds"]) == set(folds) and b["held_label_mutation_cases"] == 376, "Band-count fold coverage")
    require(b"NumPy 2.3.5" in items["BAND_COUNT_RESULTS.md"] and stack(b) == "3.12.14/2.5.5/2.3.3/1.18.1/1.9.1", "Version comparison changed")

    amount = lambda k: million(a["metrics"][k]["all"]["all"]["mae"])
    static = lambda k: million(s["metrics"][k]["all"]["mae"])
    band = lambda k: million(b["metrics"][k]["overall"]["mae"])
    lines = [
        "# Generated funding experiment anchors", "",
        f"Inputs: Git checkpoint `{BASE}`, nine exact Git blobs. "
        "Archive summary readout only, not a model fit or independent cohort.", "",
        "| Card | Verified archive anchor |", "| --- | --- |",
        f"| F1 specialist reference | Archived nested-route specialists USD {amount('forward_hurdle_and_band_specialists')}M MAE; "
        f"train median USD {amount('training_median_reference')}M; evaluator-only true-band oracle USD {amount('oracle_forward_band_specialists')}M. |",
        f"| F2 one-step controllers | Sampled/complete-information selection USD {static('selection_sampled_20261130')}M/{static('selection_full')}M; "
        f"correction USD {static('correction_sampled_20261130')}M/{static('correction_full')}M. |",
        f"| F3 transfer parity | {sum(x['passed'] for x in folds.values())}/6 folds; FY2022 residual {folds['2022']['max_probability_delta']:.5g} > {limit:g}; "
        "zero route switches; no deeper fits or controller transfer. |",
        f"| F4 amount architectures | Fixed 3/4/6/8 and training-quantile 6: USD {band('fixed3')}M/{band('fixed4')}M/{band('fixed6')}M/"
        f"{band('fixed8')}M/{band('quantile6')}M. Global hurdle USD {band('global_hurdle')}M. |",
        "| F5 capacity-matched screening | At 40 reviews each, 11/13 hits, 29 false alerts and 2 missed for each model. "
        "This differs from F4's fixed-six **predicted-dollar** threshold: 10 hits and 35 false alerts at 45 alerts. |",
        f"| F6 action/reward sensitivity | Six point estimates favor complete information; {clear} of six adjusted intervals exclude zero. |",
        f"| F7 physical input audit | 49 linked declarations. Amount values minus flags USD {c['delta_mae']:,.0f}, "
        f"97.5% interval [{c['interval'][0]:,.0f}, {c['interval'][1]:,.0f}]. |", "",
        f"F4 exact archive self-reported Python/NumPy/pandas/SciPy/scikit-learn: `{stack(b)}`. "
        "This is not the numerical library set printed in the original prose reproduction instructions.", "",
    ]
    o.output.write_text("\n".join(lines),encoding="utf-8")

if __name__ == "__main__":
    main()
