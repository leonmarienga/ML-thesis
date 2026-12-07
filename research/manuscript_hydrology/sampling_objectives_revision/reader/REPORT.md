# Offline reader for the gauge sampling and allocation revision

Rebuilt the script-free illustrated reader twice from separately reconstructed Markdown outputs. The HTML is byte-identical across the two builds. All nine added paragraphs and five pinned sources match the manuscript. The other 386 paragraphs match the parent except the edition label. Existing headings, tables, math and figure markup remain intact.

The inherited Chromium check passed offline at 1180, 390 and 320 px. It found 11 embedded figures, 33 tables, 132 native MathML nodes and 32 resolved internal links. Appendix V opened from the Contents by keyboard at all widths. No horizontal page overflow, JavaScript errors or attempted network requests occurred. Opening a source link is a separate action that may require connectivity.

To rebuild, use the exact parent ZIP and follow its reader-build/README.txt through its two adapter steps. Then run `python -B -I -S adapt_sampling_html.py OLD_READER_BUILD.py NEW_READER_BUILD.py`. Invoke the new builder with revised Markdown, the parent archive's evidence directory, its reader-build/resources.json, and the desired reading-copy.html. Run `check_content.py PARENT.html NEW.html INSERTIONS.md` with lxml. Apply the inherited demo-checks/check-reading-copy.cjs to the new reader with Playwright Core and Chromium. See BUILD.json, CONTENT.json and UA.json.

This single HTML file does not replace the already sealed review package. Seal and verify the next complete portable review edition separately.
