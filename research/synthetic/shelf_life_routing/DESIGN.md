# Finite lot-routing experiment (fictional design)

One depot, near and far zones, each needs two identical units. Each labeled unit has an expiry time; assign it once to N, F or hold. At most two units can be shipped to a zone; no recourse or subsequent horizon is scored. A unit counts only if arrival plus the stipulated usability margin is no later than its expiry. This is a mathematical acceptance rule, not product or facility guidance.

Cross four expiry rosters (2,2,5,5), (2,3,4,6), (3,4,5,6), (2,3,5), far nominal travel 2 or 3, far delay 1 or 2, common usability margin 0 or 1, and assumed high-delay probability 1/4 or 3/4. Near travel is always 1. Evaluate 64 equally counted planning cells, each with normal and delayed states and one fixed stress state with two extra delay units, which the policies cannot use. Weights are not historical probabilities.

Comparators: age-only expiry-first serving F first; the same rule serving N first; nominal route-aware total-usable optimum ignoring delay; delay-aware expected total-usable optimum; delay-aware maximum worst-zone-usable optimum. First objective ties use the secondary objective in the implementation, then fewer shipments and canonical assignment order. A no-expiry dispatch count is reported separately, not an optimizer objective. Do not promote policies on these small constructed cells.
