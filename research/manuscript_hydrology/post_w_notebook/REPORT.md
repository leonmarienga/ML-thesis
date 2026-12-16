# Post-Appendix-W offline evidence notebook

Status: executed and checked; not a new review ZIP. This update uses the exact Appendix W notebook directory as its base and adds ten pinned files. The 30 inputs now come from six immutable commits: the base manifest's source snapshot and five additional sources. New commit entries override the manifest's base source_commit for their own paths.

The notebook runs ten code cells. It retains the four previous evidence checks, exactly replays four additional Python fixtures, and verifies the pinned report of a separate fictional training rehearsal. It does not retrain models, use embargoed outcomes, collect field data or execute a human study. The Vermont input is a published-table transcription, not an original station archive. Three other new fixtures are fictional; they support only the stated conditional comparisons.

## Replay from local inputs

1. Copy the notebook directory from the delivered Appendix W ZIP.
2. Overlay this folder's files, including the ten new inputs.
3. Use Python with nbformat 5.11.1 and ipykernel 6.30.1 installed. The build itself needs no download or network source.
4. From the overlaid directory run `sha256sum -c SHA256SUMS`, then `python -Xfrozen_modules=off -I -B build.py --check`. Start the interactive notebook in that directory if desired.

A fresh directory replay reproduced the archived notebook and transcript byte for byte. A second copy with an altered timed-result input failed at the first manifest-validation cell. This is a companion evidence replay, not the full historical analysis pipeline. Next release work: finish full-size native page review and integrate this notebook into a new standalone ZIP without changing the earlier review edition.
