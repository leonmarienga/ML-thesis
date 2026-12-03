# Decision-unit and Admission Revision: six-chapter manuscript source

**Status: drafted, integrated and structurally checked in Markdown plus an HTML navigation preview.** This is a new version of the entire six-chapter source, represented as an exact patch against the frozen 51-page package's Markdown. It does not replace that delivered Word/PDF/archive, and it does not add notebook coverage or change the application.

The changes add material to methodology (§3.14), results (§4.14), discussion (§5.7), conclusion and Appendix P. The appendix separates an archived but unscored Midland warning forecast from the dynamic-rating reconstruction audit; it presents negative-clock and noise controls, declaration-versus-episode screening, two-stage inventory trade-offs, and missing-score sensitivity for the proposed human comparison. The text retains the results that go against simple policies and the reasons not to claim a new validated model. No changes to the frozen historical interpretation, 143-outcome FY2025 reservation or approved study scope.

## Exact source rebuild

1. Materialize the approved source using the [archive source-rebuild instructions](https://github.com/leonmarienga/ML-thesis/blob/0951a554dd25905ab647a1e10142c0b07ad661d2/research/manuscript_hydrology/archive_dependency_revision/REPORT.md). The parent Markdown's SHA-256 must be `4267e4c67d28bfbfd39f5132532fbcf0d566cc1de261cb303fb11b176920629d`. The figures can be kept alongside the parent source tree for an artwork-bearing preview.
2. From this directory run the following, adjusting input paths if the pinned files are staged elsewhere:

       patch --batch --fuzz=0 -o revised.md THESIS_ARCHIVE_AND_DEPENDENCY_REVISION.md THESIS_DECISION_UNIT_AND_ADMISSION_REVISION.patch
       pandoc -f markdown -t json THESIS_ARCHIVE_AND_DEPENDENCY_REVISION.md -o base.json
       pandoc -f markdown -t json revised.md -o revised.json
       pandoc -f markdown -t html5 --standalone --mathml --metadata pagetitle='Decision-unit and admission revision' revised.md -o preview.html
       python -I -S check.py base.json revised.json revised.md preview.html results.csv | cmp checks.json

   Use [the pinned episode-review-budget results.csv](https://github.com/leonmarienga/ML-thesis/blob/81cd53f74768c77f8abc606c87d00f00efcaa3cb/research/synthetic/episode_review_budget/results.csv), Git blob `e42d20b7371513e1401fdcd2912d6bf170a9f564`. The seven evidence links point to exact prior evidence on the same pinned tree.
3. The revised Markdown SHA-256 is `f166e6d50af4ca483fa667345590541013c17e8e6d5daa074c6254ec52611ece`. An exact apply reproduced the edited source byte for byte. The structural check verifies all six chapters, the order of every existing heading, all prior link instances, 11 preserved figure nodes and 15 preserved math nodes. Table P1 adds one table to the earlier 26 and independently matches all 18 numerical cells against the ledger. All 26 internal link instances resolve in the structural HTML preview.

The preview verifies navigation and structure, not image embedding, printed layout, or updated editable and PDF releases. The source checker also does not rerun physical models or participant workflows. Further packaging needs an exact artwork tree, a full layout review and fresh release replays; the [delivered 51-page package](../archive_dependency_revision/formatted/REPORT.md) remains the version to review in the meantime.
