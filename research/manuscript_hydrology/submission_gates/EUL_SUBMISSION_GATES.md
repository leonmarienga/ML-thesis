# European University of Lefke submission gates

**Checked 30 November 2026.** This records the public rules that can be verified for the Computer Engineering MSc and the specific gaps in the consolidated review copy. It is not an official checklist, a submission, a determination of ethics status, or confirmation of any student's record.

## What the university sources establish

- The [Computer Engineering graduate-program page](https://www.eul.edu.tr/en/academic/institue-of-graduate-studies-and-research/graduate-programs/computer-engineering-graduate-program/) and the [2025–26 graduate catalogue, PDF page 15](https://www.eul.edu.tr/wp-content/uploads/2025/10/Masters-Ph.D-Programs.pdf#page=15) both list English for the thesis-route MSc; the [current public handbook's programme entry, PDF page 29](https://www.eul.edu.tr/wp-content/uploads/2025/handbooks/yuksek-lisans-programlari-handbook.pdf#page=29) is consistent. English main text is appropriate for the published track. These sources do not verify a particular student's registration or whether a second-language abstract is required.
- The public [Graduate Education Regulations, Articles 18–19](https://www.eul.edu.tr/wp-content/uploads/2023/07/1-Regulations_GraduateSchool-2.pdf#page=9) assign topic and supervisor approval through the institution, require the institute's thesis specifications and the programme language, and put supervisor acceptance before application to the department for a thesis examination. Do not infer approval from delivery of an academic review copy.
- The same [public regulations, Article 20](https://www.eul.edu.tr/wp-content/uploads/2023/07/1-Regulations_GraduateSchool-2.pdf#page=11) specify a post-examination bound-copy requirement. The published text states three bound copies within one month of the examination for a student who has met all requirements. The actual submission channel, current copy practice, dates and any electronic deposit must be confirmed for the student's cohort before acting.
- The [EUL academic-integrity guidance](https://www.eul.edu.tr/wp-content/uploads/2025/10/Academic-Integrity-Procedure.pdf) addresses originality, referencing and digital tools generally. The reviewed guidance did not establish a thesis-specific generative-AI declaration, an approved tool list, a similarity threshold, or a procedure applicable to this thesis. Obtain the institution's current instructions and disclose actual assistance; do not assume its absence is permitted.
- The [EUL research ethics committee](https://www.eul.edu.tr/en/university-research-publication-ethics-committee/) handles ethics and data-protection review. The [Ethics Directive, item 2](https://www.eul.edu.tr/wp-content/uploads/2025/09/EUL-ETHICS-DIRECTIVE.pdf#page=2) describes field-specific prior-authorization review when required. No human-participant recruitment or experiment is part of the delivered evidence. Ask the supervisor to confirm whether a formal determination is needed for the archive/simulation scope and obtain an applicable determination **before** any prospective recruitment or use of participant data.

A current official Word thesis template, detailed format manual and graduate submission packet were not located in the public programme, institute, regulations, handbook or public quality-assurance pages checked. This is a search limitation, not evidence no template exists. Do not adopt a third-party overview or an old thesis as the official template.

## Decision and evidence matrix

| Gate | Review edition now | Needed for a submission candidate | Responsible |
| --- | --- | --- | --- |
| Programme and thesis title | Draft cover uses English and working title; public sources support the programme language | Compare registered programme and approved title against student record or signed proposal; confirm supervisor name, title and any co-supervisor | Author / supervisor |
| Current template and front matter | Inventory found English abstract, contents, figures, tables and references; no standalone approval, signed declaration, Turkish abstract, abbreviations, acknowledgments or AI disclosure headings in this copy | Obtain official template, front-page and pagination sequence, second-language abstract rule, citation style and word/page rules; explain any institutional exemptions rather than guessing | Graduate Institute, via author/supervisor |
| Research reference integrity | Citations and immutable evidence paths present; reviewed reports distinguish observations, simulation and model outputs | Apply mandated style; reconcile final citations after author edits; follow actual originality and disclosure procedure, author verifies declarations | Author, with technical support |
| Student contribution and AI assistance | No signed declaration; files and commits establish distinct technical activities but not author attestation | Confirm permissible uses, select accurate description of drafting, coding, research and verification assistance, record substantive author review; no false claims of unaided work or ownership | Author / supervisor |
| Thesis scope and participants | Archival evidence, test fixtures and simulation only. No participants; scripted policy comparisons are not human behavior. No FY2025 outcomes | Confirm that archive/simulation scope meets master's expectations; if participant evidence is required, obtain approvals and new agreed protocol before recruitment. Do not manufacture evidence or postpone review indefinitely | Supervisor / ethics office if applicable |
| Reproduction | Offline viewer validated; scoped archive notebook works from the exact ZIP. Additional component rebuilds are separately registered | Agree which fit/optimizer replays are essential for submission; finish those checks or document reproducibility limits explicitly | Technical work, then supervisor |
| Authorization to defend | No acceptance, forms, submission or jury appointment recorded | Supervisor accepts manuscript; author uses the department/Institute workflow and verified dates | Author / supervisor / institution |
| Final deposit | Not applicable at review stage | After examination, apply requested corrections and follow current copy/electronic-deposit instructions and applicable deadlines | Author / institution |

**Smallest next request to the author:** Share the official template or submission instructions if already available, along with the registered thesis title and supervisor's name as they should appear. For supervisor review, confirm whether the existing archive/simulation scope is acceptable and which AI-assistance or ethics statement should accompany it. No authorization is inferred to contact anyone, sign anything, or deposit materials.

**Disclosure worksheet, not a declaration:** The work has used AI assistance for research discovery, drafting and revisions, software and experiment implementation, reproducibility checks, and assembly of review materials. The author should identify the applicable contributions accurately, verify the manuscript, methods, citations and figures, describe any additional uses, and agree on the final wording with the institution before signing. Neither author verification nor supervisor acceptance is asserted here.

## Review-copy evidence

The companion [front-matter inventory](front-matter.json) is bound to DOCX SHA-256 `cbe0272e921a7f3dde46e7a4b16c59b7bbe909697bdd04bc905048e06fad86ba`. It checks exact standalone headings only. A missing heading is not itself proof that EUL requires it, and a present heading is not proof of compliance. Reproduce with:

```bash
python -I -S audit_front_matter.py /path/to/Consolidated_Research_Edition.docx | cmp - front-matter.json
```

The rendered review package, frozen Track A, and the reservation of all 143 FY2025 outcomes are unchanged. No supervisor outreach, institution submission, or participant data access occurred.
