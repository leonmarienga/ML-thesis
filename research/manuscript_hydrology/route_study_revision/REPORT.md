# Manuscript revision: joint route dependence and validation boundaries

Additive six-chapter source revision based on the immutable 60-page supervisor-review package. Adds §§3.19, 4.19 and 5.12, a conclusion paragraph and Appendix U/Table U1. It ties the 1992 monetary gate, target-blind episode overlap, Ahero sampling, Helene transport notices, exact synthetic detour stress test and the fictional tabletop application checks to their separate claims. The negative result under adverse detour dependence is preserved. Neither notice replay nor satellite classification establishes bridge access, route reliability or humanitarian effect; server fixture behavior is not evidence about actual people. No outcomes are changed or admitted.

## Rebuild the source

1. Extract `Manuscript_Source.md` from the exact [60-page release](../source_scope_review/release/REPORT.md) as `parent.md`, SHA-256 `a182045c731b4d06260db93c7c2b07cc72747cda1c60a074cecf692831a208e7`. Alternatively rebuild that release's source from its pinned parent. The original package remains byte-identical.
2. Stage the six reports from checkpoint `390428cbd1b2e65d123e4f378a51e846a1b69e83` by repository-relative path using `EVIDENCE.tsv`. Run `python -B -I -S integrate.py parent.md evidence revised.md`.
3. Independently apply `patch --batch --fuzz=0 -o via_patch.md parent.md ROUTE_STUDY.patch` and compare the outputs byte for byte. Run `python -B -I -S verify.py parent.md revised.md | cmp CHECK.json -`.

Both builds produced Markdown SHA-256 `37caa72ec6405fc2f71fd7093f91f3b64efd65f67f2d92f11d73976dbaa87588`. Pandoc confirmed all 475 prior blocks still occur in order, with 490 total blocks, six chapters, 32 native tables, 11 figures and 26 top-level Pandoc math nodes (not a renderer count). A changed staged evidence report was rejected. New Word/PDF, browser checking, executed Appendix U notebook and a portable revised release are not part of this source checkpoint. No formal filing, deployment, FY2025 access or human recruitment.
