# Original model CLI now launches from a clean offline subset

The prior numerical-only lock deliberately could not start the historical CLI. This revision installs 20 SHA-locked wheels on Linux x86-64 / CPython 3.12.16: ten wheels retained from that test, nine additional dependencies and the CI-observed threadpoolctl 3.8.0 replacing 3.7.0. The ten new file digests and byte sizes matched PyPI's versioned release metadata before the offline install. [Release manifest](ADDED_RELEASES.tsv) identifies each exact distribution and the authority for its digest. The pyogrio artifact uses CPython's stable abi3 tag, with CPython 3.11 as its minimum ABI.

## Executed checks

1. Fresh venv, no package index and no cache; hashes required for all twenty packages. `pip check` found no broken requirements.
2. Unmodified frozen `thesis_forward_models.py --help` returned its argument usage, including `--workers`. The two Python files and original requirements matched their frozen Git blob IDs. The numerical stack did not need an import stub. CPython script mode with `-I` instead drops the script directory and cannot locate the sibling module; `-E -s` preserves that directory while ignoring PYTHON environment settings and user site packages. No cohort file was opened.
3. Fictional GeoJSON round-tripped through GeoPandas and pyogrio, a WGS84 equatorial degree matched the expected geodesic distance within a micrometre, and a fictional XLSX cell round-tripped through openpyxl. These are isolated smoke tests, not a historical model fit or field validation.
4. Resolving the full frozen requirements against only this subset now fails first at `requests==2.34.2`. Other full dependencies may also be absent. Notebook, network retrieval, all hazard rebuilds and full historical refitting remain separate gates.

## Replay

Run `bash replay.sh /path/to/exact/wheels /path/to/frozen-source`. Supply only the frozen files named in the script, pinned to `b0b6edb229d112dd6d11896a512bf1112414e4f6`; no targets or model archives are needed. Collect the ten prior numerical-wheel files from the parent lock and the ten additional files from the release manifest, matching names and hashes against [WHEELS.sha256](WHEELS.sha256). The script never downloads files and does not redistribute the binary wheels. The review ZIP, Track A and the FY2025 embargo are unchanged.
