# Manuscript source revision: threshold timing and immediate relief safeguards

Five new studies are integrated into the existing six-chapter manuscript, not merely listed as future work. Sections 3.20, 4.20 and 5.13 cover methods, exact results and limitations; the conclusion and Appendix V/Table V1 preserve the strength and boundaries of each result. These distinguish simulated timing and allocation policies, the same-episode NOAA/USGS comparison and positive observation-only witness, the independent fictional AI comparator, and the audit locator that adds no funding outcome.

## Recreate the full source

1. Take `Manuscript_Source.md` from the exact [sealed 61-page joint-route edition](../route_study_revision/release/REPORT.md), SHA-256 `37caa72ec6405fc2f71fd7093f91f3b64efd65f67f2d92f11d73976dbaa87588`, or rebuild it via [the previous source checkpoint](../route_study_revision/REPORT.md). Save as `parent.md`.
2. Stage the 12 exact reports and supporting ledgers in [EVIDENCE.tsv](EVIDENCE.tsv) from commit `346d71728e7a40d5e72d57d1f8fa574c7d48ee8c` using the recorded repository-relative paths under `evidence/`.
3. In this directory:
   ```sh
   python -B -I -S integrate.py parent.md evidence revised.md
   patch --batch --fuzz=0 -o via_patch.md parent.md TIMING_RESERVE.patch
   cmp revised.md via_patch.md
   python -B -I -S verify.py parent.md revised.md evidence | cmp - CHECK.json
   ```

Both methods reproduce SHA-256 `c7ee2b6e1850695e6ad789ffbbdd198476f7e006a1990c2e4c5f9c71224a6280`. The structural check confirms all 490 previous blocks in order, 507 total, six chapters, 33 tables, 11 image nodes and 26 Markdown mathematical nodes. It separately recomputes the principal numeric witnesses from the ledgers. A clean isolated copy reproduced both builds; changing one evidence file made the assembler refuse it. That verifies source integration, not full model retraining.

The existing sealed review release is unmodified. New editable/PDF render, reader preview and executed Appendix V notebook are outstanding. No institutional filing, human study, oral-defense readiness or independent model improvement is claimed. Track A and the FY2025 embargo remain in force.
