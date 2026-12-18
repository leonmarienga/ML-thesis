# Editable successor staging, not released

The 100-page Rare-Band and Streamflow review edition stays fixed. A separate 103-page A4 candidate incorporates the two pinned source recipes: [evidence support](https://github.com/leonmarienga/ML-thesis/tree/e268286b6ba91e8fed17e5c5668f082ca8d0825f/research/manuscript_hydrology/evidence_support_integration) and [paired support](https://github.com/leonmarienga/ML-thesis/tree/9e1216979c320e25d856b337522da78c3ed664eb/research/manuscript_hydrology/paired_support_integration).

The native rebuild kept 1,269 inherited Word body nodes unchanged on removing its 22 additions. It added six editable sections, their six contents links, four native equations and a conclusion paragraph. The PDF verifier checked six link destinations, nine new external links and all pages' extracted text bounds. A contact sheet covered pages 2, 29–30, 57–59 and 69–71: the new results table continues onto page 58 with the header repeated. This was targeted inspection, not full-resolution review of every page. Page-by-page layout QA, refreshed package locators, offline release and notebook reconciliation remain open. Do not substitute this successor for the staged edition. No new experiments or outcome access occurred.

To rebuild, obtain the exact Word member from the unchanged staged archive and the earlier `integrate.py` and `verify_pdf.py` from [the pinned native directory](https://github.com/leonmarienga/ML-thesis/tree/004ba875eae9baef7047984b886edc77d5991fe1/research/manuscript_hydrology/tail_flow_native). In a writable directory run:

```sh
python adapt.py integrate.py FIRST/inserts.json SECOND/inserts.json
python stage.py Tail_Flow_Review.docx sections.json Paired_Support_Review.docx > native.json
soffice -env:UserInstallation="file://$PWD/lo-profile" --headless --convert-to pdf --outdir "$PWD" Paired_Support_Review.docx
python verify_pdf.py Paired_Support_Review.pdf native.json > pdf.json
```

Use the installed authorized LibreOffice executable, Pandoc, python-docx, lxml and PyMuPDF. The two JSON receipts document this run; serialized Word/PDF hashes need not be identical on another host.
