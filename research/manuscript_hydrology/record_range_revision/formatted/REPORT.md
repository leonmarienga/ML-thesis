# Record Identity and Measurement Range: 84-page native review proof

The [integrated T33 source](../REPORT.md), including T32 and T33, now has editable Word and an A4 PDF. This is a separately versioned manuscript proof only. It neither replaces the 80-page full review package with demos and a replay notebook nor represents a university submission.

- The scoped formatter takes the exact sealed 80-page release's DOCX, appends only pinned source fragments, and clarifies the cover's edition label and notice. The independent XML check preserved 1,024 inherited body blocks after normalizing that label, all 11 exact figure payloads, 32 internal links and six chapter bookmarks. Only the Word main XML and hyperlink relationships changed. Tables 42→44; native math objects 152→162.
- T32 is intact on page 46 and T33 on 47. Five new evidence links per table survived. Relevant methods begin on page 23, discussion updates are on 55, and conclusions on 58. Some white space is intentional to keep the evidence tables intact.
- Two builds from identical independently rebuilt source inputs gave byte-identical Word files; two fresh Writer profiles gave identical page pixels at 105 dpi, text, outlines and link rectangles on all 84 pages. All pages were inspected at overview scale and the cover, methods, tables, discussion and conclusion at reading scale.
- The manuscript-only ZIP built twice with identical bytes and verified all four content digests after extraction. Archive SHA-256 `2f246a0aafb59c0eb5a1122ce0e20f2722a8813e04681282528ef3c7e3cb5e60`, 5,765,584 bytes. Exact Word and PDF checks are in [FORMAT.json](FORMAT.json).

## Reproduce

Start with the exact sealed `assessment-support/Thesis_Evidence_Support_and_Oversight.docx` and the T33 source from the [source recipe](../REPORT.md). Supply the T32 and T33 recipe directories containing the two pinned `insertions.md` and `EVIDENCE.tsv` pairs. The formatter checks both the parent binary and source digest, then checks every appended source section before applying it. Its one presentation-only substitution is the cover note that identifies this proof. The recorded build used Pandoc 3.1.11.1 and LibreOfficeDev Writer 26.8.0.0.alpha0 (2c87e51); verification uses Python with lxml and PyMuPDF.

```sh
python -I format.py old.docx t33.md "$T32_RECIPE" "$T33_RECIPE" fragments Thesis_Record_Range.docx
mkdir -p second second_pdf
python -I format.py old.docx t33.md "$T32_RECIPE" "$T33_RECIPE" fragments2 second/Thesis_Record_Range.docx
soffice -env:UserInstallation="file://$PWD/profile1" --headless --convert-to pdf:writer_pdf_Export --outdir "$PWD" "$PWD/Thesis_Record_Range.docx"
soffice -env:UserInstallation="file://$PWD/profile2" --headless --convert-to pdf:writer_pdf_Export --outdir "$PWD/second_pdf" "$PWD/second/Thesis_Record_Range.docx"
python -I verify_format.py old.docx Thesis_Record_Range.docx second/Thesis_Record_Range.docx Thesis_Record_Range.pdf second_pdf/Thesis_Record_Range.pdf > FORMAT.json
python -I compact.py review-proof.zip
```

PDF container timestamps may differ on replay; verification checks rendered results, not timestamp equivalence. No new benchmark, participant result, funding target or protected FY2025 data.
