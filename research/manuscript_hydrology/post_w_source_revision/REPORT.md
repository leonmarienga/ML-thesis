# Post-Appendix-W six-chapter source revision

This separate manuscript source integrates the December 16 work directly into the six chapters. Sections 3.36, 4.37, 5.27 and 6.7 add the fixed-time study estimand, paired allocation and elevation uncertainty, and the clean single-fold training boundary. Chapters 1–2, all previously delivered paragraphs, references and Appendices A–W are preserved. A reversal check recovered the exact original Markdown after removing the four insertions. The verified PDF/Word/ZIP previously sent to Leon was not changed or superseded.

- Input: the exact `manuscript/Manuscript_Source.md` from the Appendix W review ZIP. SHA-256 `1514d979ae08a76891ffaa3a3d016247e7b12ab00ea57a3fa0698dcaa5ef1442`.
- Output: [integrated manuscript](MANUSCRIPT.md), SHA-256 `75164b8ef436e69ce3df294311cdd0d176bbde5376862d6d83ba685cdace307d`, Git blob `aa65a226acb8632905308457dc4aa0c194f74f90`.
- Two clean Markdown builds were byte-identical. Pandoc rendered all four new headings and the equations through HTML5/MathML. Ten grouped numerical checks matched the immutable time-budget, paired demand, elevation, single-fold training and Vermont result records.
- Rebuild with `python3 integrate.py /path/to/delivered/Manuscript_Source.md MANUSCRIPT.md` and render with `pandoc -f markdown -t html5 --mathml MANUSCRIPT.md -o preview.html`. The preview check does not qualify a new PDF/DOCX layout, notebook or native review package.
- No new model fit, institutional submission, protected outcome access, real-participant findings or field-effectiveness claims. Promotion gates remain visible in Chapter 6.
