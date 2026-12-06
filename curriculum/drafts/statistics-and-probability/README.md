# Statistics and probability — authoring draft / پیش‌نویس تألیف

Twenty-seven bilingual LMD lessons for the first four of seven planned chapters, 108 quiz blocks per locale, 81 review cards per locale, twenty-two interactive plots, five distribution charts, and 76 glossary terms. Each example and exercise is original. The 20-value lab is explicitly synthetic. This folder is outside courses/ and is NOT synced to the website. Run `python scripts/lmdkit.py check curriculum/drafts/statistics-and-probability`. Full CMS validation, visual widget review, independent scientific review and course registration are required before promotion. The remaining 19 planned lessons are not authored.

## Section-level source map

| Lesson | Reference |
|---|---|
| Statistics, data science and ML | [OpenStax §1.1](https://openstax.org/books/introductory-statistics-2e/pages/1-1-definitions-of-statistics-probability-and-key-terms), [Berkeley Stat 210A](https://www.stat.berkeley.edu/~wfithian/courses/stat210a/introduction.html), [Google ML](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml) |
| Population and sample | OpenStax §1.1 |
| Variables | [§1.2](https://openstax.org/books/introductory-statistics-2e/pages/1-2-data-sampling-and-variation-in-data-and-sampling), [§1.3](https://openstax.org/books/introductory-statistics-2e/pages/1-3-frequency-frequency-tables-and-levels-of-measurement) |
| Sampling and bias | §1.2 (unequal inclusion probabilities qualified in original explanation) |
| Tables and graphs | §1.3, [§2.1](https://openstax.org/books/introductory-statistics-2e/pages/2-1-stem-and-leaf-graphs-stemplots-line-graphs-and-bar-graphs), [§2.2](https://openstax.org/books/introductory-statistics-2e/pages/2-2-histograms-frequency-polygons-and-time-series-graphs) |
| Center | [§2.5](https://openstax.org/books/introductory-statistics-2e/pages/2-5-measures-of-the-center-of-the-data) |
| Spread and quartiles | [§2.3](https://openstax.org/books/introductory-statistics-2e/pages/2-3-measures-of-the-location-of-the-data), [§2.7](https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data) |
| 20-observation lab | Original synthetic dataset applying chapters 1–2 |

Quartiles explicitly use the median-of-halves convention; do not assume all software quantile methods agree. This is not an official university syllabus.

## Lab acceptance

Report data provenance and units; counts [2,11,6,1]; mean 13.5; median 13; mode 12; Q1=11, Q3=15.5, IQR=4.5; sample variance 255/19; SD about 3.6635. No population inference from the synthetic records. Use a standard-library verification, and explain an independent exercise without relying on the plot. A live-site check has not yet been performed.

## Chapter 2 — Probability and Bayes

Six original lessons: [LMD chapter](chapters/02-probability-and-bayes.lmd). References: [OpenStax Chapter 3](https://openstax.org/books/introductory-statistics-2e/pages/3-introduction) and [MIT 18.05 Spring 2022 readings 1b, 2 and 3](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/readings/). Map: sample space → OpenStax §§3.1, 3.3 / MIT readings 1b–2; counting → MIT reading 1b; conditional probability → OpenStax §§3.1, 3.3–3.4 / MIT reading 3; independence → OpenStax §3.2 / MIT reading 3; total probability and Bayes → MIT reading 3. References verified at course reading index / section heading level; examples independently authored. No calculus is needed in this finite-event chapter. Numeric answer keys checked independently with exact rational arithmetic and combinatorics. In the Bayes example, expected counts are model expectations, not real measurements. Full CMS and widget render checks are pending because the course is not registered or synced.

## Chapter 3 — Random variables and distributions

Seven original [LMD lessons](chapters/03-random-variables.lmd). Source map: [OpenStax chapter 4](https://openstax.org/books/introductory-statistics-2e/pages/4-introduction) (§4.1 discrete law, §4.3 binomial, §4.6 Poisson), chapters 5–6 (uniform and normal); [MIT 18.05 reading index](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/readings/) readings 4a and 5b (discrete and continuous random variables). Checked publicly indexed section titles and reading index; original derivations and examples, not reproduced exercises. PMF is reserved for discrete probability and PDF for continuous density. Three bar charts show actual discrete values rather than interpolated probabilities; four plot widgets explore continuous parameters or densities. Normal CDF calculations use Python standard-library NormalDist in regression tests. General integration is marked as a calculus extension; geometric and hypergeometric are previews, not full coverage. Review of live rendering and independent subject-matter sign-off remain pending.

## Chapter 4 — Expectation and covariance

Six original [LMD lessons](chapters/04-expectation-and-covariance.lmd). References for editorial checking: [OpenStax §4.2](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation), [chapter 7](https://openstax.org/books/introductory-statistics-2e/pages/7-introduction), chapter 12 (correlation), and [MIT 18.05 reading index](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/readings/) for joint laws, covariance, LLN and CLT. These are reference pointers; fresh section-level external verification and independent scientific review remain pending. Examples and derivations independently authored. Finite-variance WLLN is justified by Chebyshev, classical iid CLT is stated rather than proved; there is no universal sample-size threshold. Distinguish population SD from sampling SE, zero covariance from independence, and finite-population variance denominator conventions. Numeric examples are checked by standard-library rational arithmetic and exhaustive enumeration of all simple random pairs from a finite population. Four plot widgets and two joint/mass charts; live rendering not yet verified.
