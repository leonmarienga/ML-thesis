# Optional funding edition: clean review rehearsal

This checks the optional research source edition, **not** the existing fixed supervisor copy and **not** a new statistical validation. Scientific artifact snapshot: `70251840d013e727eade37baab91e3709b714928`. The funding and illustration files used are enumerated by [56 SHA-256 entries](funding_review_artifact_sha256.json).

**Passed.** A clean Python 3.12.14 virtual environment with no installed packages verified the manuscript rebuild, 33 relative dependencies, and 16 claim fragments in Table T19 from the immutable receipts. It recomputed the five original forward amount MAEs from 1,880 rows; separately executed the static, band-count, screening, reward/action and physical study checkers (e.g. 12,032 static rows, 16,168 reward/action rows and 9,024 physical comparison rows). Two runs were identical; deliberately modifying one screen result receipt stopped the checker before any claim was accepted. The [full receipt](funding_edition_review_checks.json) records the scope and counts. No model retraining, old-batch replay, web data ingestion, participant work, or access to any FY2025 outcomes occurred in the rehearsal.

**Jupyter notebook.** All six code cells ran without error in a clean Jupyter dependency environment (3.12.14) with the supported IPykernel in-process kernel. Two executed notebooks were byte-identical. An attempt to run a separate nbclient kernel failed because the sandbox denied local socket resolution; the notebook's standard separate process/server launch therefore remains untested here. The in-process notebook does not require a browser or listen on a socket. [Executed notebook](Funding_Edition_Offline_Review.executed.ipynb) and [observed versions](notebook-observed.constraints) are provided; the version list is not a universal wheel hash lock. To interactively run the notebook on a normal workstation, open it with Jupyter and set `ML_THESIS_REPO` to the checkout's absolute path or launch the kernel with the checkout root as its working directory.

**Rendered HTML.** Pandoc 3.1.11.1 generated an HTML reading preview with 18 actual rendered tables (T10 is a pointer and T19 adds one table), 9 inline SVGs, 2 embedded PNGs, 106 MathML nodes, no unresolved included links and no Pandoc warnings. Display PNGs are embedded; linked local evidence remains adjacent in the checkout. Crucially, rendering only single-backslash math delimiters preserved currency amounts, which the default dollar-math parser turned into equations. Two conversions gave identical bytes; see [preview checks](funding_html_preview_checks.json). This checks structure, not browser layout or print pagination. The bundled Chromium executable is absent in this environment; the attempted LuaLaTeX build had no installed `lualatex.fmt` and did not produce a PDF. No new Word/PDF package or official template was certified. The existing fixed supervisor package remains available.

## Reproduce from the research branch

From repository root, to verify without network or third-party Python imports:

    python -m venv --without-pip clean-review
    clean-review/bin/python -I -S research/funding_rl/verify_funding_edition.py . > review.json
    cmp review.json research/funding_rl/funding_edition_review_checks.json

To recreate the optional HTML beside its Markdown source (rather than copying it away from local evidence):

    clean-review/bin/python research/funding_rl/render_funding_html.py .

On supported Python/Linux, to create the executed notebook in a separate environment:

    python -m venv notebook-review
    notebook-review/bin/pip install -r research/funding_rl/notebook-observed.constraints
    notebook-review/bin/python research/funding_rl/build_funding_review_notebook.py . verified.ipynb

The offline checks are not a replacement for the complete model-training notebook, reproducibility of all prior batches, formal EUL formatting or practitioner validation.
