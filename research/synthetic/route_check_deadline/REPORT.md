# Route verification can consume the service window

**Exact fictional logistics stress test.** Prior work varied verification reliability and imposed a check burden; here delay changes the set of feasible on-time trips rather than subtracting a utility cost. No trips or authentic route probabilities are inferred.

One indivisible load has two routes. Main takes one hour when open, detour two when open. Choose one now, or wait one hour to get a noisy signal of main-route opening and then choose one route. No redispatch, capacity conflict, partial service or travel-time variance. Success means the entire load arrives by the hard horizon (arrival exactly at the cutoff counts). Main-open prior varies across 20/50/80%; detour-open probability is 90% when main is open and 20/60/90% otherwise; the signal correctly identifies either main state at 55/75/95%, independent of detour state conditional on main. Horizons are one, two and three hours. Parameters illustrate uncertainty and are not field estimates.

For each scenario, compare best immediate dispatch against the best implementable signal-to-route mapping within that fixed known law. The waiting policy never observes the actual route states; it sees only the noisy signal. Computes both direct policies and all four signal mappings on all eight states per law, using exact integer weights. An independent signal-wise joint-probability calculation agrees for every waiting optimum.

| Hours remaining | Wait wins / ties / loses across 27 laws | Range of waiting minus immediate |
| --- | --- | --- |
| 1 | 0 / 0 / 27 | −80 to −20 pp |
| 2 | 0 / 3 / 24 | −70 to 0 pp |
| 3 | 11 / 16 / 0 | 0 to +7 pp |

At two hours the verification signal cannot make the detour arrive on time after waiting; so waiting cannot improve on immediate main dispatch, and may lose to the immediate detour. At three hours both still fit, and the two constant signal mappings ensure access to the immediate policies' success probabilities under these assumptions. At main prior 50%, conditional detour availability 60% if main is closed and signal reliability 95%, best immediate success is 75% at two and three hours. Waiting achieves 50% at two hours, 78.25% at three: the same verification quality changes from −25 pp to +3.25 pp solely because of the service cutoff.

This comparison is a best-in-law synthetic bound for a waiting decision, not evidence that a verifier knows the law or that aid reaches households. Future application needs actual receipt times, travel distributions, closure persistence, multiple loads and a defensible service horizon. Do not infer a field deadline or actionable dispatch policy. No participants, model promotion, protected-reference changes or FY2025 outcomes. Reproduce with `node deadline.mjs | cmp - result.json`.
