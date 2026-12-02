# RQ5 data-handling acceptance matrix (proposed, synthetic only)

| ID | Fictional input / action | Required result before live use |
| --- | --- | --- |
| R01 | Open data entry with no approved/enabled study | No recruitment link, participant input, or research logging. Offline fictional demo available separately. |
| R02 | Human-only session requests advice through UI, direct service call, cached navigation or offline assets | No recommendation access; refusal is enforced beyond display controls. Both human arms still have the same permitted review time. |
| R03 | Repeat a participant token with a new session, or replay an earlier session | Preserve the assigned participant arm or block the duplicate according to approved design. No extra independent unit created. |
| R04 | Submit an ordinary decision, an explicitly infeasible plan, and a packet abandoned before final submission | Distinct states survive export. A missing outcome is never scored as automatic zero. |
| R05 | Append an identity-like field or replace an allowed reason code with free text | Output rejected or field never collected under an approved allowlist. No leakage through errors, optional analytics, metadata or diagnostics. |
| R06 | Analyst attempts to read linkage, consent or contact records | Denied. Exported analysis has no link, token derivation secret, contact, or embedded path. |
| R07 | Withdraw one generated member of a pair before approved lock | Authorized token lookup; stop collection; honor approved deletion; show the planned missing/attrition rule without deleting the counterpart. Audit evidence discloses no participant content. |
| R08 | Recover an old backup after simulated withdrawal | Deleted records are not reintroduced into the live workspace or regenerated analysis, following the approved backup/reconciliation plan. |
| R09 | Request release of a rare-category split, cell with a single synthetic person, or joint table enabling subtraction | Hold for disclosure review; release only approved aggregate. Removing names alone does not suffice. |
| R10 | Rebuild AI-only candidate with same synthetic packets but change a hybrid participant's allocations | AI inputs, budgets and outcomes remain unchanged; the AI run is a separate comparator. |
| R11 | Inspect app and service traces, storage, errors and network during a synthetic session | No unapproved analytics, direct identifiers or plan details in logs; any mandatory infrastructure logging is approved and disclosed. |
| R12 | Compare scorer and evidence versions across human-only, hybrid and independent AI run | Common frozen score definition, matched packet evidence/version and locked advice release; recorded drift blocks comparative analysis. |

Status of all deployed checks: **not run**. This is an acceptance specification, not a test result, risk certification, participant study or policy approval.
