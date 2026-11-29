# Optional thesis source: add the archived cyclone rainfall comparison

The [complete follow-up manuscript](../manuscript_integrated_arrival/edition/THESIS_PHYSICAL_ALLOCATION_FOLLOWUP.md) integrates Appendix H and T18, with signposts in Chapters 3–6. This is the optional Markdown edition only. The fixed supervisor Word/PDF handoff stays unchanged.

The table uses the eight already-scored storm families, including the large Ian error, and compares same-run HRRR second-day precipitation against repeating the earlier 24-hour forecast. It describes a purposive retrospective physical comparison. It establishes neither exact public release/receipt time nor storm-population skill, and it introduces no FEMA feature or operational claim.

## Rebuild

Use the exact five files linked by path and commit in [manifest.json](manifest.json), naming each input by its manifest key. With Python and Pandoc 3.1.11.1:

    python -I -S build.py inputs fresh
    cmp manifest.json fresh/manifest.json
    cmp APPENDIX_H.md fresh/APPENDIX_H.md

The builder reads and verifies frozen numerical outputs; it does not repeat the forecast comparison. It reconstructs the eight paired differences, summary values and check counts, requires unique historical insertion points, and verifies exact recovery of the prior edition on reversing its changes. Two invocations produced identical source. A modified score input was rejected. The complete Markdown lives beside the previous edition's same 26 relative dependencies and 11 figures. No formatted edition or institutional clearance is asserted.
