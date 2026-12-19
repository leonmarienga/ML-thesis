# Streamflow transfer and initial-obligation manuscript integration

**Drafted and source-verified.** [Integrated six-chapter manuscript](MANUSCRIPT.md) adds Methods §3.43, Results §4.43, Discussion §5.33 and Conclusion §6.10. It compares the selected Washita, Big Dry Creek and Llano cases without pooling their discharge scales or scoring an archive failure. It separates initial signed-obligation estimation from later band transitions and records why aggregate workload and revised plans do not qualify as early features. The cross-case table uses the same lead and imposed delay within each case and does not imply a common population or an operational feed. No experiment was rerun.

## Exact rebuild

Start from the [previous six-chapter source](https://github.com/leonmarienga/ML-thesis/blob/bcdbe242aac50d501448b7c4fb072ecab7ab8ffd/research/manuscript_hydrology/clock_and_episode_integration/MANUSCRIPT.md) (Git blob `ad32d78ce1d48c1bf4b4693be32025239f91ddb9`). Run `python build.py previous.md inserts.json rebuilt.md && cmp rebuilt.md MANUSCRIPT.md`. The recipe checks exact base and output byte digests, reconstructs the unedited source by removing just the added blocks, and verifies six chapter anchors. Two Python executions matched each other and a separate text assembly. The earlier chapters, citations and appendices are not overwritten.

This is a source revision for the next consolidated edition, not a re-render of the delivered 104-page package or evidence for forecast deployment. No changes to official submission, participant status, scientific promotion, frozen Track A or any FY2025 outcome.
