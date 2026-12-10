# Manuscripts-only supervisor review copy

The sealed 77-page six-chapter review archive exceeds the private chat's per-file upload limit. The full archive was delivered to the author with a verified owner-only Library link. This optional compact copy retains exact Word and PDF manuscript bytes for reviewers who do not need to run the project. It is **not** a new manuscript edition, new evidence bundle, or replacement for the full archive.

| Artifact | SHA-256 |
| --- | --- |
| Full archive, [release seal](../release/REPORT.md) | `a0ff25dd5274fc7368150306f2eb3b9b0da6579db8bb9df22b858bb46ea72bf2` |
| Thesis Manuscripts for Supervisor Review.zip (5,708,144 bytes) | `8920e86777b957d98bc5a7276953f0b43645539dd55ab5f33cf047b9bdc096ac` |
| Word manuscript | `cc174de223de79711a3271506bc6478e2e8b27f969b7dbb14c259f20e43d992e` |
| A4 PDF manuscript | `e8f7a7458ad254d0ef4215ffa3a507d389446a71c6760f103904c455f2a20e32` |

Two builds matched exactly; a fresh extraction passed all three payload hashes, byte comparison to both sealed originals, and the PDF page-count check. A mismatched parent was refused without writing an output. The exact ZIP was saved privately and independently read back with matching bytes. The compact copy was not sent to a supervisor or submitted.

Rebuild with `python -I -B build.py "Thesis Evidence Units and Validation.zip" "Thesis Manuscripts for Supervisor Review.zip"`. The ZIP contains the two manuscripts, a scope note, and their checksum manifest. For the offline demos, notebooks, detailed evidence, or reproduction instructions, use the full seal. No protected inputs were read or altered.
