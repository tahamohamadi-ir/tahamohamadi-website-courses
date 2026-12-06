# Internal editorial audit 01 — 2026-12-06

Baseline: 06a489b0bfb6446908af2921b4ec17c530fcd1b6. All seven chapter files retrieved. Lesson definition/example excerpts and the 184 canonical quiz prompts/answer values inspected. This is an internal first pass, not exhaustive bilingual line-by-line proofreading or peer review. No published course files changed.

| Finding | Action |
|---|---|
| Signed error convention differs between chapters 1 and 7 | Align chapter 1 to observed minus predicted; absolute error unchanged. |
| SRS definition lacked explicit fixed-size without-replacement scope | Specify it in both locales. |
| Discrete positive-mass support confused with topological support | Distinguish both in lesson and glossary. |
| MIT chapter 4 references too broad | Replace lesson pointers with readings 4b, 5a, 6a, 6b, 7a, 7b as appropriate; normal distribution pointer 5b–5c. Verified reading titles, not full PDF claim review. |
| LLN proof assumed Chebyshev without rationale | Add Markov-on-squared-deviation explanation in both locales. |
| Power chart rounded last value inaccurately | Correct from 0.912313 to 0.912315 using standard normal CDF. |
| Missing chapter/cumulative tests and formula handout | Add 50 original bilingual review items in 9 assessments and formula sheets for all chapters. |

Remaining: full bilingual proofread, verification of all source claims and URLs, stronger question bank (multi-step problems, proofs, larger authentic datasets), independent specialist review, accessibility/render checks and statistics CMS import. Curriculum gaps for supplemental/follow-on courses: exponential/geometric/hypergeometric beyond previews, chi-square/categorical tests, ANOVA, multiple/logistic regression, Bayesian inference, nonparametric inference and study design. Do not equate introductory coverage with mathematical statistics or a complete software course.
