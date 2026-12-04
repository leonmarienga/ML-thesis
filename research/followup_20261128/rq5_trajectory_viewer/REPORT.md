# RQ5 offline tabletop trajectory viewer

Open [the single-file demonstration](tabletop.html) in a browser from a local checkout or download. It is an offline component of the research prototype, not a hosted study, dispatch service or evaluation of human behavior.

The viewer renders the same three fictional decision packets for all three scripted paths. Choose **Hold all stock in RED**, then inspect **BLUE**. The hybrid card retains all six units even though its next request is infeasible on the closed east route. The unaided card can feasibly send one unit west, but the least-zone coverage is still zero because east has positive need. In **GREEN**, an absent hybrid response has no score. The earlier RED choice changes later hybrid stock only; the two comparator trajectories stay fixed. The fixed AI stand-in is not a learned policy or estimate of an AI treatment effect. The mode also distinguishes units sent from delivered weighted service and exposes the scripted sequence without claiming to enforce actual arm access or timing.

**Inspection workflow.** Choose one of four fixed first-packet hybrid alternatives and a packet. Read the common needs, route caps and arrival assumptions next to the three separate stock ledgers. Select the read-only receipt text to copy the exact trace for that state. No name, free text, file import, storage, authentication, contact, service request or network integration is used.

## Build and validate

The upstream evaluator and scripted fixture are vendored byte-for-byte from [the previously verified replay](https://github.com/leonmarienga/ML-thesis/tree/0c0be14af82bc01d12db47c58181e15c50c8af73/research/followup_20261128/rq5_arm_replay). The build verifies all three input blob IDs and the original baseline receipt. The browser displays generated outputs; it does not silently implement a second scoring formula.

1. Use Python 3.12: `python -B build_viewer.py rebuilt.html rebuilt.json | cmp - BUILD.txt`, then compare against `tabletop.html` and `FIXTURE.json`. The clean-folder rebuild was byte-identical. A single added newline in the vendored scorer reproduced a fail-closed build before output.
2. Run `python -B -I verify_fixture.py | cmp - CHECK.txt` for independent arithmetic across the four hybrid paths. The final hybrid stock is 2, 6, 4 or 0 for the original, hold, spread and full-stock alternatives. The two comparators are invariant. Feasible zero, infeasible zero and missing remain separate.
3. Run local Chromium with Playwright: `node check_browser.cjs ABSOLUTE_HTML ABSOLUTE_JSON` (set `PLAYWRIGHT_MODULE` and `CHROMIUM_PATH` as needed). [Receipt](BROWSER.json) records all 36 viewport-state combinations, 108 rendered cards and all receipt exports matched, no page overflow, network or JavaScript errors, native keyboard selection including the receipt button, and visual desktop/mobile checks. Not a formal screen-reader or cross-browser verification. No participant input or real evidence collected.

No change to the fixed 56-page review archive, Track A or closed FY2025 outcomes. A genuine comparison still needs a frozen actual AI policy, prospective study approval, authenticated information controls, valid matched review conditions, and a governed data workflow.
