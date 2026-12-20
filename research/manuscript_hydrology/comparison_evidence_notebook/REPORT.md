# Additional offline notebook for the 108-page review edition

**Executed and exact-replay tested.** The [new notebook](Comparison_Evidence.executed.ipynb) adds four small code checks beside the original 17-cell companion, which stays unmodified. The new cells verify 11 exact inputs, execute seven Node comparison-guard tests, replay the fictional case-register CLI and independent order enumeration, and reconcile the archived Llano summary. The Llano check does not reload gauges or calculate new predictions. The case-register check does not execute a controller or collect observations. Neither the notebook nor the viewer calibrates a real response decision.

A fresh isolated Python process replayed all 17 legacy cell outputs against the executed notebook and transcript. The new four cells ran in two separate directory trees, producing identical notebook/transcript bytes. One mutated Llano byte was refused. The legacy input digest remains in its original notebook; the add-on [manifest](ADDON_INPUTS.json) records 11 Git locators, exact file sizes and SHA-256 digests.

The archived add-on is Jupyter-compatible, but it was executed by the supplied standard-Python runner (with Node 24 for two software checks), not by a Jupyter kernel or web server. The current clean environment lacked the Jupyter dependencies. This is a verifier of selected results, not full training, browser acceptance, independent research, or provision of participant or FY2025 data.

## Clean replay

Copy the files in this directory to the add-on root and materialize only the 11 exact Git objects in `ADDON_INPUTS.json` beneath `sources/` as listed. Keep the original 104-page companion notebook directory untouched. Then run:

```sh
python3 -I -B replay.py --check
python3 -I -B replay.py --check --legacy PATH_TO_ORIGINAL_NOTEBOOK_DIRECTORY
```

The second command checks the legacy code and exact prior transcript before checking the addition. The integration ZIP should embed both notebook trees and all pins so that no Git, external URL, payment or separate download is needed by the reviewer. This checkpoint does not stage or release that ZIP. Frozen Track A and the FY2025 embargo are unchanged.
