# Release readiness — statistics and probability

All 46 original core lessons and fifteen optional supplemental lessons are authored in both languages. Authoring complete is not a release approval.

| Gate | State |
|---|---|
| Planned lesson coverage | 46 core + 15 supplement authored |
| Stable slugs and dependency checks | CI to verify |
| Original examples and numerical regression tests | Added; CI to verify |
| Source-to-lesson exact reference audit | 46-pointer inventory and MIT reading index corrections; full claim verification pending |
| Independent scientific and bilingual editorial review | Pending |
| Cumulative assessments and diagnostic coverage | First draft: 13 assessments, 77 items, bilingual keys; independent validation and CMS integration pending |
| Accessibility, charts, interactive rendering, mobile/desktop | Pending |
| Full CMS draft import and dry run of statistics itself | Pending; outside courses/ |
| Course registration, controlled promotion and live smoke test | Pending |

Do not merge as a published course merely because the existing-site Dry Run passes. No changes to existing published course sources in this commit. Future assessments can extend the 46-lesson baseline with separately labeled review units; do not claim comprehensive mathematical statistics coverage. Suggested follow-on topics: ANOVA, categorical tests, multiple regression, nonparametric methods and Bayesian inference in a subsequent course or supplemental plan.

Internal first-pass review: [Audit 01](review/AUDIT-01.md), [source map](review/SOURCE-MAP.md), [assessment pack](assessments/README.md), formula sheets [FA](review/FORMULAS.fa.md) / [EN](review/FORMULAS.en.md).

Chapter 8 extends introductory scope to categorical tests, one-way ANOVA, rank tests, multiple linear regression and experimental design. The core exams still cover chapters 1–7 only. Remaining follow-on topics include logistic regression, repeated-measures/mixed models, ANOVA contrasts, Bayesian inference, and additional distributions. The supplement is subject to the same release gates.

Chapter 9 drafts geometric/hypergeometric, exponential/gamma/chi-square, beta Bayesian updating, logistic regression and balanced factorial ANOVA. Core exams still cover chapters 1–7 only. Remaining priorities: repeated measures, mixed effects, missingness, supplemental exam, rendering and review.

Chapter 10 and supplemental assessments now drafted. The 9 core exams remain unchanged; four additional assessments cover chapters 8–10. Remaining: full scientific and bilingual editorial review, CMS rendering and course registration. The course is introductory with applied extensions, not a comprehensive graduate statistics curriculum.

Software lab extension: common Python/R/SPSS scripts and advanced Python mixed-model/MI lab added. Verify Python/R CI and separately execute SPSS in a licensed installation. Full scientific review and visual CMS audit remain pending.
