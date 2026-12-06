# Release readiness · Statistics and Probability

The authoring draft contains 46 core lessons and 15 supplemental lessons in Persian and English. Chapters 1–7 form the main study route. Chapters 8–10 extend it with applied inference, probability models and longitudinal data.

| Gate | State |
|---|---|
| Editorial review | Targeted corrections recorded in [Audit 02](review/AUDIT-02.md). [Source inventory](review/SOURCE-MAP.md) covers every lesson. |
| Structure and bilingual parity | Local course and curriculum checks pass. Django accepts the 10-chapter bundle with zero errors and warnings. |
| Examples and assessments | Numerical checks and 18 repository tests pass. Both worked-key sheets agree with the 77-item canonical bank. |
| Local CMS rehearsal | No-write preview and actual draft import pass against an isolated in-memory database. 61 lessons and 10 chapters per locale. Repeat preview reports no changes. |
| Independent subject review | Pending. The completed review was editorial. |
| Course registration and production preview | Pending. The course is outside `courses/`. The sync endpoint requires a course record before it can preview an import. |
| Browser acceptance and release | Pending. Check formulas, charts, quizzes, keyboard access and mobile/desktop layouts in both locales. The owner publishes the reviewed drafts. |

[Standalone assessments](assessments/README.md) include seven core chapter checks, the core midterm and final, and four supplemental assessments. The formula sheets are available in [Persian](review/FORMULAS.fa.md) and [English](review/FORMULAS.en.md).

Software lab extension: common Python/R/SPSS scripts and advanced Python mixed-model/MI lab added. Verify Python/R CI and separately execute SPSS in a licensed installation. Full scientific review and visual CMS audit remain pending.
