# Editorial review 02 · 2026-12-06

Source baseline [GitHub main at 31a2413](https://github.com/tahamohamadi-ir/tahamohamadi-website-courses/commit/31a2413f44fb6f1538b18c01862f3c425029f717). This editorial pass covered the main method statements across 61 lessons, the 77-item assessment bank, and targeted changes in both languages.

| Area | Finding and revision | Evidence |
|---|---|---|
| Population and sample | The Persian definition could be read as calculating both the parameter and the statistic from the sample. It now distinguishes the population characteristic from the statistic computed on the observed sample. | [OpenStax §1.1](https://openstax.org/books/introductory-statistics-2e/pages/1-1-definitions-of-statistics-probability-and-key-terms) |
| Descriptive lab | The 20-value example teaches manual analysis. The lab now also guides the reader through collecting 20 fresh values, documenting the design and checking a reproducible report. | Original field exercise and existing synthetic worked key |
| Welch comparison | The symmetric worked case gives integer degrees of freedom. An additional unequal-size, unequal-variance example shows fractional degrees of freedom and a 95% interval, with the signed effect interpreted in context. | [NIST §1.3.5.3](https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm). Separately recomputed, with df 9.36228288, t 1.96396101 and CI [−0.43522637, 6.43522637]. |
| Sign test | The lesson now defines the conditional sign-balance null when differences of zero are dropped, states the sampling conditions and explains when a median interpretation is valid. | [NIST sign test](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/signtest.htm) for the sign-count procedure |
| Regression residuals | The unbiased error-variance result now specifies the fixed full-rank design and uncorrelated homoscedastic errors with zero mean. The text distinguishes estimating the error variance from estimating the error SD and calculating training RMSE. | [Penn State STAT 501, Lesson 1](https://online.stat.psu.edu/stat501/Lesson01) and [Lesson 2](https://online.stat.psu.edu/stat501/Lesson02) |
| Assessments | The printable answer sheets now show numerical results in both languages, with the existing method and lesson reference. The tests check matching prompts, points and key rows against the canonical bank. | 13 assessments and 77 questions checked in each locale |

Course and curriculum validators reported zero errors. All 18 repository tests passed. Django's LMD validator accepted the ten-chapter bundle without warnings. The actual sync endpoint passed a no-write preview, created 122 lesson drafts and 20 localized chapters in an isolated in-memory database, then reported no changes on a repeat preview.

The [release checklist](../RELEASE-CHECKLIST.md) tracks independent subject review, production CMS registration and bilingual browser acceptance. The assessment files are standalone materials. The LMD bundle contains the 244 in-lesson quizzes per locale.
