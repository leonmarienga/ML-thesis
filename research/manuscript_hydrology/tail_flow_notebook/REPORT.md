# Offline evidence companion for the 100-page thesis candidate

Executed, tested and staged; not released. Start from the notebook directory in the delivered December 17 Integrated Evidence Review ZIP. Overlay this revision's changed notebook files and twelve pinned additions under `inputs/`; `INPUTS.json` records each file's exact Git path, commit, blob ID, byte length and SHA-256.

The 13 code cells check 42 files. The three added cells (1) reconcile selected archived upper-limit and review-queue summary counts, (2) repeat the exact rare-band design calculations, and (3) reconstruct the archive-based Washita experiment and full prediction ledger from the USGS transcription. They do not refit a funding model, reconstruct release clocks, add new historical disaster observations, validate physical forecasting or use FY2025 outcomes.

Use Python with nbformat 5.11.1 and ipykernel 6.30.1 installed. From the notebook directory run `sha256sum -c SHA256SUMS` and `python -Xfrozen_modules=off -I -B build.py --check`. The replay needs no network and uses temporary directories for scripts that generate files. It is not full thesis retraining. `REPLAY_QA.txt` records a clean replay and input-integrity failure check.
