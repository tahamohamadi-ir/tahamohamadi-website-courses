# Curriculum baseline audit / بررسی وضعیت اولیه
    
Inspected Git commit `56e909d1bc121d26c250639e6b9f0f967d082e0c`. The inventory was extracted from all 23 LMD files (20 chapter files, three glossaries); selected bodies, course manifests, source maps, authoring rules, checker and workflows were inspected. This is a structure and architecture audit, not a line-by-line scientific re-review of 160 lessons.
    
| Course | Chapters | LMD lesson blocks | Quiz fences (one locale) | Glossary terms |
|---|---:|---:|---:|---:|
| Elementary Linear Algebra | 14 | 73 | 312 | 171 |
| Cognitive Neuroscience | 4 | 20 | 81 | 62 |
| English Language | 2 | 67 | 284 | 120 |
| Total | 20 | 160 | 677 | 353 |
    
Counts refer to source blocks, not published URLs, independent grading validation, or separate learning outcomes. English has 33 grammar blocks and 34 vocabulary blocks, including the supplementary grammar-example vocabulary lesson; prior documentation was one lesson behind. Existing linear algebra audit records previous validation; do not reinterpret that as a fresh review. For language lessons, tables and retrieval tasks are often more useful than forced graphical widgets.
    
Findings and decisions:
- `sync.yml` iterates through all `courses/*/` and sends bundles to the website. Do not merge empty LMD scaffolds into this boundary; keep plans under curriculum instead. Older scaffold PR #1 should be reconciled or superseded before merge; preserve the real cognitive-neuroscience slug. PR #25 is unrelated and not changed here.
- `check.yml` runs the checker and bundle builds but previously did not execute existing unit tests. Add regression tests and curriculum validation to CI.
- Existing authoring supports course-local dependencies; cross-course links and paths remain planning metadata until the CMS contract is updated.
- Next scientific-review priorities: cognitive neuroscience historical/physiological claims and source granularity; English source-map and quiz ambiguity; numerical and bilingual semantic verification across disciplines; accessibility and actual deployed page checks. No independent reviewer or live site verification is asserted.
