# Independent design check

`node verify_independent.mjs` counts positions and predecessors by directly scanning each arm's order list, rather than using the validator's incremental counters. It verifies 16 case-by-position cells and 12 distinct ordered predecessor pairs in each of the two scripted arms. Four simple cyclic rotations fill all 16 position cells too, but fill only 4 of 12 predecessor pairs per arm: they are not interchangeable with the registered sequences. No mechanism or size of a human order effect is inferred. An incomplete real sample could break either balance condition; reporting should compare assigned and observed coverage separately and follow a predeclared missingness policy.

The four deterministic AI slot keys are not four randomized human observations and do not become 32 observations by repeating a case score for each exposure. For independent cases a descriptive AI-only average could use the same predeclared case weights as the human arms. For shared inventory a new register must include ordered block and initial state; the same alert or case identifier can produce a different plan at different stock levels.

Exhaustive enumeration of all 10,626 sets of four distinct sequences yields 24 position-balanced sets, of which only six also balance every first-order predecessor pair. This is a four-case combinatorial result, not a probability about a real study or evidence about effects.

This register does not randomize people, freeze actual case payloads or solve any allocation. Before a study, freeze the case text/attachments, public-versus-hidden evidence, scoring contract and executable policy by content hash. Institutional/supervisor clearance and an approved assignment and missingness procedure remain separate.
