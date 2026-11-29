# Optional manuscript supplement: physical records and decision-time provenance
This source-only editorial variant builds upon the separately released [wildfire staffing variant](https://github.com/leonmarienga/ML-thesis/tree/dec3eafa1d8acc965f54917854769e4cb424da7a/research/followup_20261128/manuscript_imsr_annex). It does not replace the supervisor-review package or introduce a financial feature. It adds Chapter 3–5 cross-references, extends the table inventory, and appends [Appendix E](APPENDIX_E.md) with two tables computed from the pinned results and four source notes. No changes to the conclusion, software, benchmark or FY2025 embargo. This is not a formatted or institutionally cleared release.

The wildfire null comparisons report losses that the synthetic-prior result did not beat, identify a source field that can reflect future growth, and quantify missing restart days. The cyclone evidence separates copied study time, clock compatibility, exact archived edition and independent receipt. The positive archive matches do not establish first dissemination, and the negative cases do not establish that the warning was absent. Neither source passed an operational promotion gate.

## Reproduce the manuscript source
1. Reconstruct the earlier IMSR edition using its pinned builder and inputs. Save its full Markdown output as a file named base in a fresh input folder. The base digest is 855eea25bb4bae6421c623ea90d5cd8008fc59587852201880e4cfa43cae3de0.
2. Use the six remaining immutable URLs in [manifest.json](manifest.json) to retrieve raw source bytes; save each input under its manifest key.
3. Run the builder against the input folder with a fresh output path:

       python -I -S build.py inputs rebuilt
       cmp manifest.json rebuilt/manifest.json
       cmp APPENDIX_E.md rebuilt/APPENDIX_E.md

The builder verifies all seven hashes, reads the tables directly from the pinned numerical inputs, requires unique edit markers, refuses to overwrite an output directory and reverses all additions to verify the preceding manuscript stays identical. The full output retains the base manuscript's original relative asset paths and must be placed alongside its existing assets for rendering. This does not rerun the underlying experiments, retrieve protected records or publish the editable thesis.
