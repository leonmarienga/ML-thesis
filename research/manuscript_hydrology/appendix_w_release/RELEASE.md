# Appendix W review revision

**Thesis Appendix W Review Revision.zip** has 6,122,957 bytes and SHA-256 `207264c41a61ccf02d495078d39be9f82ce5f051c7a0fbf2d13af69df46cf029`. Extract the archive before opening `START_HERE.html`. The package includes six chapters, a 97-page A4 PDF, editable Word, manuscript source, three offline demonstrations, and a scoped executed evidence notebook. The previous T43 archive is preserved. This is a revision for review, not an institutional submission.

The [native stage](../appendix_w_native_stage/NATIVE_STAGE.md) preserved the PDF's initial 95 pages in both text and full-page raster comparisons; pages 96–97 were visually reviewed. The offline landing page locates the new appendix, connects three locally runnable demos, including the fictional complete-service view, and links the documentary-only Fiona comparison. Two builds of the same pinned native inputs were byte-identical. Clean extraction checked all 77 payload hashes; a changed service fixture was refused. At 390 and 1180 CSS px all 13 landing links resolved locally, including a page-96 PDF pointer; six actual viewer navigations produced no page errors, remote requests or horizontal overflow.

## Clean replay

The separate reproduction path uses the exact delivered T43 ZIP, the three exact native artifacts in the [native-stage record](../appendix_w_native_stage/NATIVE_STAGE.md), and the 13 paths in [ADDED_INPUTS.json](ADDED_INPUTS.json) staged below one local root. The generator does not download material or train models.

```sh
python -IB pack_next.py 'Thesis Evidence and Timing Revision.zip' NATIVE_DIR EVIDENCE_DIR Review.zip
unzip -q Review.zip -d unpacked-review
bash replay.sh unpacked-review /path/to/notebook-python /path/to/chromium
```

Fresh checks match the five-cell notebook transcript, runoff/area/panel supplement, route export, paired-service rebuild, and documentary Fiona arithmetic. Repeated fast export testing of the paired-service module hit intermittent Chromium download-event timeouts despite observed export clicks and no page errors. The verified replay spaces real download gestures 650 ms apart; two fresh extracts each matched all 42 downloads, 630 on-screen values and both invalid-state refusals. This does not establish the root cause or support rapid bulk downloads. Displayed science, fixture and shipped viewer bytes are unmodified. Linux Chromium 158.0.8127.0 was tested; native Windows Office, cross-browser behavior and assistive technology were not.

The notebook does not refit or independently validate funding models, run SWMM, infer field performance, or evaluate human participants. Fiona remains a single descriptive episode with no signed final target. The 143-case FY2025 embargo and frozen Track A are untouched. Separate ethics, supervision and submission gates remain in force.
